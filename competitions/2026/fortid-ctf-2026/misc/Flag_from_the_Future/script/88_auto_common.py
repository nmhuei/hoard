import subprocess,time,os,sys
s=sys.argv[1] if len(sys.argv)>1 else 'FortID{R3al_L1f3_H4'
for ix in range(45):
 t=time.time()
 p=subprocess.run(['python3','85_prepare_block.py',s],capture_output=True,text=True)
 if p.returncode:print('PREP ERROR',p.stderr,flush=True);break
 with open('88_latest_out.txt','w') as out,open('88_latest_progress.log','w') as err:
  q=subprocess.run(['./85_exhaustive'],stdout=out,stderr=err)
 if q.returncode:print('EXEC ERROR',open('88_latest_progress.log').read()[-300:],flush=True);break
 rows=open('88_latest_out.txt').read().splitlines()
 combos=[r.split(' first=')[0] for r in rows]
 common=os.path.commonprefix(combos) if combos else ''
 print('ROUND',ix,'prefix',s,'nresults',len(combos),'common',repr(common),'time',round(time.time()-t,2),'cutoffs',p.stdout.strip().split('cutoffs ')[-1].split(' base ')[0],flush=True)
 if not common:
  print('BRANCH STOP candidates',rows[:25],flush=True)
  break
 s+=common
 print('CONFIRMED',s,flush=True)
 open('88_confirmed_prefix.txt','w').write(s+'\n')
 if '}' in common:
  print('CLOSING BRACE',s,flush=True);break
print('END',s,flush=True)
