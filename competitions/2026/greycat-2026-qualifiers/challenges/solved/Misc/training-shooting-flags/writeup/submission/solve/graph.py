#!/usr/bin/env python3
"""Build a wire graph from a recovered ECP5 netlist and provide a combinational evaluator.

Driver of a wire = (instname, outport).  We model each SLICE output:
  F0 = lut4(K0, A0,B0,C0,D0)   (A0=lsb .. D0=msb)
  F1 = lut4(K1, A1,B1,C1,D1)
  OFX0 = M0 ? F1 : F0
  OFX1 = M1 ? FXB : FXA
  FCO  = carry out (CCU2 mode). Computed below.
  Q0/Q1 = sequential -> treated as graph leaves (state), value supplied externally.

Input muxes: A0MUX="1" => A0 tied to const 1; "A0" => use wire. (same B/C/D, halves 0/1)
Unconnected inputs default to 0.
"""
import re, sys
sys.setrecursionlimit(100000)
from parse_netlist import parse, norm_init

class Netlist:
    def __init__(self, path):
        self.cells = parse(path)
        self.driver = {}   # wire -> (inst, outport)
        OUTPORTS = ['F0','F1','Q0','Q1','OFX0','OFX1','FCO','WDO0','WDO1','WDO2','WDO3','WADO0','WADO1','WADO2','WADO3']
        for inst,c in self.cells.items():
            for op in OUTPORTS:
                if op in c['ports']:
                    w = c['ports'][op]
                    self.driver[w] = (inst, op)
        # precompute init ints
        for inst,c in self.cells.items():
            p=c['params']
            c['K0'] = norm_init(p['LUT0_INITVAL']) if 'LUT0_INITVAL' in p else 0xFFFF
            c['K1'] = norm_init(p['LUT1_INITVAL']) if 'LUT1_INITVAL' in p else 0xFFFF
            c['MODE'] = p.get('MODE','LOGIC').strip('"')
            c['INJ0'] = p.get('CCU2_INJECT1_0','YES').strip('"')
            c['INJ1'] = p.get('CCU2_INJECT1_1','YES').strip('"')

    def lut4(self, init, a,b,c,d):
        idx = (a&1) | ((b&1)<<1) | ((c&1)<<2) | ((d&1)<<3)
        return (init >> idx) & 1

    def lut2(self, init4, a, b):
        idx = (a&1) | ((b&1)<<1)
        return (init4 >> idx) & 1

    def get_in(self, inst, port):
        """Return the wire (or constant) feeding `port` of cell inst, honoring xMUX="1"."""
        c = self.cells[inst]
        muxname = port + 'MUX'
        if muxname in c['params']:
            mv = c['params'][muxname].strip('"')
            if mv == '1':
                return ('const',1)
            if mv == '0':
                return ('const',0)
        if port in c['ports']:
            return ('wire', c['ports'][port])
        return ('const',0)

    def eval_input(self, inst, port, state, cache):
        kind,val = self.get_in(inst, port)
        if kind=='const':
            return val
        return self.eval_wire(val, state, cache)

    def eval_wire(self, wire, state, cache):
        # state: dict wire->0/1 for FF Q outputs and primary inputs
        if wire in state:
            return state[wire]
        if wire in cache:
            return cache[wire]
        if wire not in self.driver:
            # undriven (e.g. external clk, const) -> 0
            cache[wire]=0
            return 0
        inst, op = self.driver[wire]
        cache[wire] = 0  # guard against combinational loops (shouldn't happen)
        v = self.eval_out(inst, op, state, cache)
        cache[wire]=v
        return v

    def eval_out(self, inst, op, state, cache):
        c = self.cells[inst]
        if op in ('Q0','Q1'):
            # sequential leaf: must be in state; if not, 0
            w = c['ports'][op]
            return state.get(w, 0)
        # cycle guard on (inst,op) using cache (mirrors eval_wire's wire guard)
        ck = ('__out__', inst, op)
        if ck in cache:
            return cache[ck]
        cache[ck] = 0  # break combinational loops -> 0 on re-entry
        v = self._eval_out_inner(inst, op, c, state, cache)
        cache[ck] = v
        return v

    def _eval_out_inner(self, inst, op, c, state, cache):
        if op == 'F0':
            a=self.eval_input(inst,'A0',state,cache); b=self.eval_input(inst,'B0',state,cache)
            cc=self.eval_input(inst,'C0',state,cache); d=self.eval_input(inst,'D0',state,cache)
            l4=self.lut4(c['K0'], a,b,cc,d)
            if c['MODE']=='CCU2':
                # S0 = LUT4_0 ^ gated_cin_0 ; gated_cin_0 = (INJECT1_0=="YES")?0:CIN
                gcin = 0 if c['INJ0']=='YES' else self.eval_input(inst,'FCI',state,cache)
                return l4 ^ gcin
            return l4
        if op == 'F1':
            a=self.eval_input(inst,'A1',state,cache); b=self.eval_input(inst,'B1',state,cache)
            cc=self.eval_input(inst,'C1',state,cache); d=self.eval_input(inst,'D1',state,cache)
            l4=self.lut4(c['K1'], a,b,cc,d)
            if c['MODE']=='CCU2':
                # S1 = LUT4_1 ^ gated_cin_1 ; gated_cin_1 = (INJECT1_1=="YES")?0:cout_0
                co0 = self._ccu2_cout0(inst,state,cache)
                gcin = 0 if c['INJ1']=='YES' else co0
                return l4 ^ gcin
            return l4
        if op == 'OFX0':
            f0=self.eval_out(inst,'F0',state,cache); f1=self.eval_out(inst,'F1',state,cache)
            m0=self.eval_input(inst,'M0',state,cache)
            return f1 if m0 else f0
        if op == 'OFX1':
            fxa=self.eval_input(inst,'FXA',state,cache); fxb=self.eval_input(inst,'FXB',state,cache)
            m1=self.eval_input(inst,'M1',state,cache)
            return fxb if m1 else fxa
        if op == 'FCO':
            return self.eval_fco(inst, state, cache)
        # WDO/WADO: distributed RAM write data pass-through, treat as 0 (not used in ROM read)
        return 0

    def _ccu2_cout0(self, inst, state, cache):
        """Carry out of CCU2 half0 (authoritative yosys CCU2C sim):
           LUT4_0 = lut4(INIT0;A0,B0,C0,D0); LUT2_0 = lut2(INIT0[3:0];A0,B0)
           gated_lut2_0 = (INJECT1_0=="YES")?0:LUT2_0
           cout_0 = (~LUT4_0 & gated_lut2_0) | (LUT4_0 & CIN)"""
        c=self.cells[inst]
        a=self.eval_input(inst,'A0',state,cache); b=self.eval_input(inst,'B0',state,cache)
        cc=self.eval_input(inst,'C0',state,cache); d=self.eval_input(inst,'D0',state,cache)
        l4=self.lut4(c['K0'],a,b,cc,d)
        l2=self.lut2(c['K0']&0xF, a, b)
        gl2 = 0 if c['INJ0']=='YES' else l2
        cin=self.eval_input(inst,'FCI',state,cache)
        return ((~l4 & gl2) | (l4 & cin)) & 1

    def eval_fco(self, inst, state, cache):
        """COUT = (~LUT4_1 & gated_lut2_1) | (LUT4_1 & cout_0)   (CCU2C)."""
        c=self.cells[inst]
        if c['MODE']!='CCU2':
            return 0
        a=self.eval_input(inst,'A1',state,cache); b=self.eval_input(inst,'B1',state,cache)
        cc=self.eval_input(inst,'C1',state,cache); d=self.eval_input(inst,'D1',state,cache)
        l4=self.lut4(c['K1'],a,b,cc,d)
        l2=self.lut2(c['K1']&0xF, a, b)
        gl2 = 0 if c['INJ1']=='YES' else l2
        co0=self._ccu2_cout0(inst,state,cache)
        return ((~l4 & gl2) | (l4 & co0)) & 1

    def all_ffs(self):
        """Return list of FF Q wires (Q0/Q1 outputs that exist)."""
        qs=[]
        for inst,c in self.cells.items():
            for op in ('Q0','Q1'):
                if op in c['ports']:
                    qs.append(c['ports'][op])
        return qs

    def ff_din_wire(self, qwire):
        """Given a Q output wire, return the wire feeding its D-input (DI0/DI1)."""
        inst,op = self.driver[qwire]
        di = 'DI0' if op=='Q0' else 'DI1'
        c=self.cells[inst]
        if di in c['ports']:
            return c['ports'][di]
        return None

if __name__=='__main__':
    nl = Netlist(sys.argv[1])
    ffs = nl.all_ffs()
    print(f"{len(ffs)} FFs")
