"""Training100 verified, rolling Drive backups. No credentials or records in logs."""
import os, json, csv, io, hashlib, datetime, urllib.request, urllib.parse, urllib.error, uuid, sys
BASE='https://www.googleapis.com/drive/v3/files'
UPLOAD='https://www.googleapis.com/upload/drive/v3/files'
TAG='training100-backup-v1'
def req(url, method='GET', data=None, headers=None):
    try:
        with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=headers or {},method=method),timeout=45) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'{method}: HTTP {e.code}') from None
def enc(v): return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def query(v): return urllib.parse.urlencode(v)
def secret(k):
    v=os.environ.get(k,'').strip()
    if not v: raise RuntimeError('Missing secret: '+k)
    return v
def snapshot():
    import subprocess, tempfile, ssl
    ca="-----BEGIN CERTIFICATE-----\nMIIDxDCCAqygAwIBAgIUbLxMod62P2ktCiAkxnKJwtE9VPYwDQYJKoZIhvcNAQEL\nBQAwazELMAkGA1UEBhMCVVMxEDAOBgNVBAgMB0RlbHdhcmUxEzARBgNVBAcMCk5l\ndyBDYXN0bGUxFTATBgNVBAoMDFN1cGFiYXNlIEluYzEeMBwGA1UEAwwVU3VwYWJh\nc2UgUm9vdCAyMDIxIENBMB4XDTIxMDQyODEwNTY1M1oXDTMxMDQyNjEwNTY1M1ow\nazELMAkGA1UEBhMCVVMxEDAOBgNVBAgMB0RlbHdhcmUxEzARBgNVBAcMCk5l\ndyBDYXN0bGUxFTATBgNVBAoMDFN1cGFiYXNlIEluYzEeMBwGA1UEAwwVU3VwYWJhc2Ug\nUm9vdCAyMDIxIENBMIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAqQXW\nQyHOB+qR2GJobCq/CBmQ40G0oDmCC3mzVnn8sv4XNeWtE5XcEL0uVih7Jo4Dkx1Q\nDmGHBH1zDfgs2qXiLb6xpw/CKQPypZW1JssOTMIfQppNQ87K75Ya0p25Y3ePS2t2\nGtvHxNjUV6kjOZjEn2yWEcBdpOVCUYBVFBNMB4YBHkNRDa/+S4uywAoaTWnCJLUi\ncvTlHmMw6xSQQn1UfRQHk50DMCEJ7Cy1RxrZJrkXXRP3LqQL2ijJ6F4yMfh+Gyb4\nO4XajoVj/+R4GwywKYrrS8PrSNtwxr5StlQO8zIQUSMiq26wM8mgELFlS/32Uclt\nNaQ1xBRizkzpZct9DwIDAQABo2AwXjALBgNVHQ8EBAMCAQYwHQYDVR0OBBYEFKjX\nuXY32CztkhImng4yJNUtaUYsMB8GA1UdIwQYMBaAFKjXuXY32CztkhImng4yJNUt\naUYsMA8GA1UdEwEB/wQFMAMBAf8wDQYJKoZIhvcNAQELBQADggEBAB8spzNn+4VU\ntVxbdMaX+39Z50sc7uATmus16jmmHjhIHz+l/9GlJ5KqAMOx26mPZgfzG7oneL2b\nVW+WgYUkTT3XEPFWnTp2RJwQao8/tYPXWEJDc0WVQHrpmnWOFKU/d3MqBgBm5y+6\njB81TU/RG2rVerPDWP+1MMcNNy0491CTL5XQZ7JfDJJ9CCmXSdtTl4uUQnSuv/Qx\nCea13BX2ZgJc7Au30vihLhub52De4P/4gonKsNHYdbWjg7OWKwNv/zitGDVDB9Y2\nCMTyZKG3XEu5Ghl1LEnI3QmEKsqaCLv12BnVjbkSeZsMnevJPs1Ye6TjjJwdik5P\no/bKiIz+Fq8=\n-----END CERTIFICATE-----\n".encode('ascii')
    der=ssl.PEM_cert_to_DER_cert(ca.decode('ascii'))
    if hashlib.sha256(der).hexdigest()!='807025ad50d4ed219d2c9c7d299c004f824eb00cf7f65afef607d07b72e6cafa':
        raise RuntimeError('Supabase CA fingerprint mismatch')
    ca_file=tempfile.NamedTemporaryFile()
    ca_file.write(ca)
    ca_file.flush()
    env={**os.environ,'PGPASSWORD':secret('SUPABASE_BACKUP_KEY'),'PGSSLMODE':'verify-full','PGSSLROOTCERT':ca_file.name,'PGCONNECT_TIMEOUT':'15'}
    sql="select coalesce(json_agg(t),'[]'::json) from (select session_key,payload,user_id from public.training_sessions order by session_key) t"
    for host in ('aws-0-eu-central-1.pooler.supabase.com','aws-1-eu-central-1.pooler.supabase.com'):
        p=subprocess.run(['psql','-X','-w','-h',host,'-p','5432','-U','training100_backup.bycdeoixtwwvtvfqrdrd','-d','postgres','-At','-v','ON_ERROR_STOP=1','-c',sql],env=env,capture_output=True,timeout=40)
        if p.returncode==0:break
        err=p.stderr.decode(errors='replace').lower()
        reason=next((label for pattern,label in [('certificate verify failed','TLS certificate verification'),('root certificate','TLS root certificate'),('password authentication failed','Password authentication'),('tenant or user not found','Pooler tenant or user not found'),('could not translate host','DNS'),('connection refused','Connection refused'),('timeout','Timeout'),('permission denied','SQL permission denied'),('no pg_hba','Host authentication policy')] if pattern in err),'Other PostgreSQL error')
        print(host+': '+reason)
    else: raise RuntimeError('Database connection failed (pooler authentication, TLS or network)')
    rows=json.loads(p.stdout)
    if not rows or len(rows)>78 or len({r['user_id'] for r in rows})!=1:
        raise RuntimeError('Unexpected database snapshot; no rotation performed')
    return {r['session_key']:r['payload'] for r in rows}
def csv_bytes(db):
    out=io.StringIO(newline='')
    w=csv.writer(out)
    w.writerow(['session_key','date','start','end','done','skipped','exercise','set','kg','reps','rir','completed','notes','weight','form','creatine'])
    def safe(v):
        return "'"+v if isinstance(v,str) and v.startswith(('=','+','-','@','\t','\r')) else v
    for k,s in sorted(db.items()):
        for t in s.get('sets') or [{}]:
            w.writerow([safe(v) for v in [k,s.get('date'),s.get('start'),s.get('end'),s.get('done'),s.get('skipped'),t.get('exercise'),t.get('set'),t.get('kg'),t.get('reps'),t.get('rir'),t.get('completed'),s.get('notes'),s.get('weight'),s.get('form'),s.get('creatine')]])
    return out.getvalue().encode('utf-8-sig')
def groups(files):
    result={}
    for f in files:
        p=f.get('appProperties',{})
        g=p.get('generation')
        kind=p.get('kind')
        if p.get('owner')==TAG and g and kind in ('json','csv'):
            result.setdefault(g,{}).setdefault(kind,[]).append(f)
    return result
def complete(g):
    return all(len(g.get(k,[]))==1 and g[k][0]['appProperties'].get('verified')=='yes' for k in ('json','csv'))
def rotation(files):
    gs=groups(files)
    valid=sorted((g for g in gs if complete(gs[g])),reverse=True)
    return [f['id'] for g in valid[3:] for kind in ('json','csv') for f in gs[g][kind]]
def selftest():
    files=[]
    for i in range(5):
        for kind in ('json','csv'):
            files.append({'id':str(i)+kind,'appProperties':{'owner':TAG,'generation':str(i),'kind':kind,'verified':'yes'}})
    files.append({'id':'partial','appProperties':{'owner':TAG,'generation':'9','kind':'json','verified':'yes'}})
    assert set(rotation(files))=={'0json','0csv','1json','1csv'}
    assert rotation(files[:6])==[]
    assert json.loads(enc({'1-1':{'done':True}}))['1-1']['done']
    print('Rotation self-test OK')
def main():
    selftest()
    db=snapshot()
    raw=enc(db)
    digest=hashlib.sha256(raw).hexdigest()
    token=json.loads(req('https://oauth2.googleapis.com/token','POST',query({'client_id':secret('GOOGLE_CLIENT_ID'),'client_secret':secret('GOOGLE_CLIENT_SECRET'),'refresh_token':secret('GOOGLE_REFRESH_TOKEN'),'grant_type':'refresh_token'}).encode(),{'Content-Type':'application/x-www-form-urlencoded'}))['access_token']
    h={'Authorization':'Bearer '+token}
    def listing():
        files=[]; page=None
        while True:
            p={'q':"trashed = false and appProperties has { key='owner' and value='"+TAG+"' }",'fields':'nextPageToken,files(id,appProperties)','pageSize':100}
            if page: p['pageToken']=page
            r=json.loads(req(BASE+'?'+query(p),headers=h))
            files.extend(r.get('files',[]));page=r.get('nextPageToken')
            if not page:return files
    def patch(fid,props):
        req(BASE+'/'+fid,'PATCH',enc({'appProperties':props}),{**h,'Content-Type':'application/json'})
    files=listing()
    gs=groups(files)
    valid=sorted((g for g in gs if complete(gs[g])),reverse=True)
    if not valid or gs[valid[0]]['json'][0]['appProperties'].get('digest')!=digest:
        gen=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'-'+uuid.uuid4().hex[:8]
        created=[]
        try:
            for kind,data,mime in [('json',raw,'application/json'),('csv',csv_bytes(db),'text/csv')]:
                props={'owner':TAG,'generation':gen,'kind':kind,'digest':digest,'verified':'no'}
                fid=json.loads(req(BASE+'?fields=id','POST',enc({'name':'Training100-'+gen+'.'+kind,'mimeType':mime,'appProperties':props}),{**h,'Content-Type':'application/json'}))['id']
                created.append((fid,props))
                req(UPLOAD+'/'+fid+'?uploadType=media','PATCH',data,{**h,'Content-Type':mime})
                if req(BASE+'/'+fid+'?alt=media',headers=h)!=data:raise RuntimeError('Backup verification failed')
            for fid,props in created:patch(fid,{**props,'verified':'yes'})
        except Exception:
            for fid,_ in created:
                try:req(BASE+'/'+fid,'DELETE',headers=h)
                except Exception:pass
            raise
        print('New JSON and CSV verified')
    else: print('Unchanged snapshot; no new generation')
    files=listing()
    for fid in rotation(files):
        req(BASE+'/'+fid,'DELETE',headers=h)
    print('Rotation complete')
if __name__=='__main__':
    try:
        if '--self-test' in sys.argv:selftest()
        else:main()
    except Exception as e:
        print('Backup failed: '+(str(e) if isinstance(e,RuntimeError) else type(e).__name__))
        sys.exit(1)
