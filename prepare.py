"""Same checks for the local preview and GitHub Actions."""
import gzip,hashlib,json,pathlib,zipfile
base=pathlib.Path(__file__).resolve().parent
archive=base/'dist/game.zip'
target=base/'site'
def check(ok,message):
    if not ok: raise SystemExit(message)
with archive.open('rb') as file:
    check(file.read(2)==b'PK','Expected ZIP. Install Git LFS and run git lfs pull.')
    file.seek(0)
    digest=hashlib.file_digest(file,'sha256').hexdigest()
check(digest==(base/'dist/SHA256SUMS').read_text().split()[0],'Archive SHA-256 mismatch')
with zipfile.ZipFile(archive) as z:
    size=sum(info.file_size for info in z.infolist())
    check(size<=200_000_000,'Published site exceeds 200 MB')
    files=set(z.namelist())
    check({'index.html','manifest.webmanifest','sw.js','wasm-cache.json','wasm-manifest.json'}<=files,'Missing entry points')
    check(len(files)==len(z.infolist()),'Duplicate files')
    for name in files:
        check(not name.startswith('/') and not set(name.split('/'))&{'..','.git','Wasm-Debug'} and not any(c in name for c in ('\\',':')) and not name.endswith(('.psym','.symbols','.pdb','.map','.uproject','.dll')),'Unexpected path '+name)
    manifest=json.loads(z.read('manifest.webmanifest'))
    check(manifest['scope']=='./' and manifest['start_url']=='./','Must support a subpath')
    check(all(icon['src'].removeprefix('./') in files for icon in manifest['icons']),'Missing icon')
    check(b'ue-sw-isolation' in z.read('index.html'),'Missing isolation opt-in')
    modules=[n for n in files if n.endswith('.wasm.vzg')]
    check(len(modules)==1,'Expected one game module')
    with z.open(modules[0]) as src, gzip.GzipFile(fileobj=src) as decoded:
        check(decoded.read(8)==b'\0asm\x01\0\0\0','Invalid WebAssembly module')
    check(not target.exists() or not any(target.iterdir()),'Use a clean site directory')
    z.extractall(target)
print('Release verified',digest,size,'bytes',len(files),'files')
