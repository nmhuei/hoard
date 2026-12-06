import mitm as a,recover as r,bit_solver as m
for ra,rb in [(8,32),(7,33),(10,30)]:
 tea=(m.rr>=ra)&(m.rr<=rb)&(m.cc>=7)&(m.cc<=33)
 w=(m.q90>145)&(m.whitefrac>.15)
 d=(m.q90<60)&(m.std<15)&(m.neutralfrac>.8)
 known=(w|d)[m.rr,m.cc]&~tea | (w[m.rr,m.cc]&tea)
 for mask in range(8):
  out,b=m.build_equations(2,mask,known,d[m.rr,m.cc].astype('uint8'))
  t,s,ku,rest=r.get_syndrome_system(out[2],b[2])
  cor=a.find_corrections(t,s)
  if cor and len(cor[0])<=4:
   indices=[ku[i][2] for i in cor[0]]
   data,stat=r.fix_and_solve(out[2],b[2],indices)
   print(ra,rb,mask,len(indices),repr(data[:15]) if data else None,flush=True)
