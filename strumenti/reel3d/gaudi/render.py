import sys,subprocess,os
from playwright.sync_api import sync_playwright
from shot import open_page
k=int(sys.argv[1]); a,b=int(sys.argv[2]),int(sys.argv[3]); tmp=f'part{k}.tmp.mp4'
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,noise=c0s=3:c0f=t+u','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','17','-preset','veryfast','-threads','1',tmp],stdin=subprocess.PIPE)
with sync_playwright() as p:
    br,pg=open_page(p)
    for i in range(a,b):
        pg.evaluate(f'seek({i/30})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=93))
    br.close()
ff.stdin.close(); assert ff.wait()==0; os.rename(tmp,f'part{k}.mp4')
