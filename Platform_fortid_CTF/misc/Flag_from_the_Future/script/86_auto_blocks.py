import subprocess,re,sys,time
s=sys.argv[1] if len(sys.argv)>1 else 'FortID{R3al_L1f'
for ix in range(15):
 t=time.time()
 p=subprocess.run(['python3','85_prepare_block.py',s],capture_output=True,text=True)
 if p.returncode:print('PREP ERROR',p.stderr,flush=True);break
 with open('86_latest_out.txt','w') as out,open('86_latest_progress.log','w') as err:
  q=subprocess.run(['./85_exhaustive'],stdout=out,stderr=err)
 rows=open('86_latest_out.txt').read().splitlines()
 print('round',ix,'prefix',s,'found',len(rows),'time',round(time.time()-t,2),'params',p.stdout.strip(),flush=True)
 print('candidates',rows[:20],flush=True)
 if len(rows)!=1:
  print('BRANCH OR FAILURE; STOP at:',s,flush=True)
  break
 part=rows[0].split(' first=')[0]
 s+=part
 print('CONFIRMED',s,flush=True)
 open('86_progressive_prefix.txt','w').write(s+'\n')
 if '}' in part:
  print('CLOSING BRACE DETECTED',s,flush=True)
  break
print('FINAL',s,flush=True)
