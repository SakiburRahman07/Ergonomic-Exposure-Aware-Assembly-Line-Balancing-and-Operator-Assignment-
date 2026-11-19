import sys,re,subprocess,urllib.parse
BASE="https://cloud.cnr.it/owncloud/public.php/webdav/"
def ls(path=""):
    out=subprocess.run(["curl","-s","-L","--max-time","120","-X","PROPFIND","-H","Depth: 1","-u","j5BZvG1sXPzh6x1:",BASE+path],capture_output=True).stdout.decode("utf-8","replace")
    res=[]
    for blk in re.findall(r'<d:response>(.*?)</d:response>',out,flags=re.S):
        h=re.search(r'<d:href>([^<]+)</d:href>',blk).group(1)
        h=urllib.parse.unquote(h).replace("/owncloud/public.php/webdav/","")
        sz=re.search(r'getcontentlength>(\d+)<',blk)
        res.append((h,int(sz.group(1)) if sz else None))
    return [r for r in res if r[0].strip("/")!=path.strip("/")]
if __name__=="__main__":
    for h,s in ls(sys.argv[1] if len(sys.argv)>1 else ""): print(h,s)
