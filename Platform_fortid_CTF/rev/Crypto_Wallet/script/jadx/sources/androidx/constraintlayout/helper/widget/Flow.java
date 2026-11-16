package androidx.constraintlayout.helper.widget;

import android.content.Context;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import android.view.View;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.HashMap;
import p032t.c;
import p032t.d;
import p032t.e;
import p032t.f;
import p032t.g;
import p032t.h;
import p034u.b;
import p036v.q;
import p036v.r;

/* JADX INFO: loaded from: classes.dex */
public class Flow extends r {

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final g f1119i;

    public Flow(Context context, AttributeSet attributeSet) {
        super(context, attributeSet);
        this.f3304a = new int[32];
        this.f = new HashMap();
        this.f3305c = context;
        super.e(attributeSet);
        g gVar = new g();
        gVar.f3152f0 = 0;
        gVar.g0 = 0;
        gVar.f3153h0 = 0;
        gVar.f3154i0 = 0;
        gVar.f3155j0 = 0;
        gVar.f3156k0 = 0;
        gVar.f3157l0 = false;
        gVar.f3158m0 = 0;
        gVar.f3159n0 = 0;
        gVar.f3160o0 = new b();
        gVar.f3161p0 = null;
        gVar.f3162q0 = -1;
        gVar.f3163r0 = -1;
        gVar.f3164s0 = -1;
        gVar.f3165t0 = -1;
        gVar.f3166u0 = -1;
        gVar.v0 = -1;
        gVar.f3167w0 = 0.5f;
        gVar.f3168x0 = 0.5f;
        gVar.f3169y0 = 0.5f;
        gVar.f3170z0 = 0.5f;
        gVar.A0 = 0.5f;
        gVar.f3138B0 = 0.5f;
        gVar.f3139C0 = 0;
        gVar.f3140D0 = 0;
        gVar.f3141E0 = 2;
        gVar.f3142F0 = 2;
        gVar.f3143G0 = 0;
        gVar.f3144H0 = -1;
        gVar.f3145I0 = 0;
        gVar.f3146J0 = new ArrayList();
        gVar.f3147K0 = null;
        gVar.f3148L0 = null;
        gVar.f3149M0 = null;
        gVar.f3151O0 = 0;
        this.f1119i = gVar;
        if (attributeSet != null) {
            TypedArray typedArrayObtainStyledAttributes = getContext().obtainStyledAttributes(attributeSet, q.b);
            int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
            for (int i2 = 0; i2 < indexCount; i2++) {
                int index = typedArrayObtainStyledAttributes.getIndex(i2);
                if (index == 0) {
                    this.f1119i.f3145I0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 1) {
                    g gVar2 = this.f1119i;
                    int dimensionPixelSize = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                    gVar2.f3152f0 = dimensionPixelSize;
                    gVar2.g0 = dimensionPixelSize;
                    gVar2.f3153h0 = dimensionPixelSize;
                    gVar2.f3154i0 = dimensionPixelSize;
                } else if (index == 11) {
                    g gVar3 = this.f1119i;
                    int dimensionPixelSize2 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                    gVar3.f3153h0 = dimensionPixelSize2;
                    gVar3.f3155j0 = dimensionPixelSize2;
                    gVar3.f3156k0 = dimensionPixelSize2;
                } else if (index == 12) {
                    this.f1119i.f3154i0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 2) {
                    this.f1119i.f3155j0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 3) {
                    this.f1119i.f3152f0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 4) {
                    this.f1119i.f3156k0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 5) {
                    this.f1119i.g0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 37) {
                    this.f1119i.f3143G0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 27) {
                    this.f1119i.f3162q0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 36) {
                    this.f1119i.f3163r0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 21) {
                    this.f1119i.f3164s0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 29) {
                    this.f1119i.f3166u0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 23) {
                    this.f1119i.f3165t0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 31) {
                    this.f1119i.v0 = typedArrayObtainStyledAttributes.getInt(index, 0);
                } else if (index == 25) {
                    this.f1119i.f3167w0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 20) {
                    this.f1119i.f3169y0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 28) {
                    this.f1119i.A0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 22) {
                    this.f1119i.f3170z0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 30) {
                    this.f1119i.f3138B0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 34) {
                    this.f1119i.f3168x0 = typedArrayObtainStyledAttributes.getFloat(index, 0.5f);
                } else if (index == 24) {
                    this.f1119i.f3141E0 = typedArrayObtainStyledAttributes.getInt(index, 2);
                } else if (index == 33) {
                    this.f1119i.f3142F0 = typedArrayObtainStyledAttributes.getInt(index, 2);
                } else if (index == 26) {
                    this.f1119i.f3139C0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 35) {
                    this.f1119i.f3140D0 = typedArrayObtainStyledAttributes.getDimensionPixelSize(index, 0);
                } else if (index == 32) {
                    this.f1119i.f3144H0 = typedArrayObtainStyledAttributes.getInt(index, -1);
                }
            }
        }
        this.f3306d = this.f1119i;
        g();
    }

    @Override // p036v.c
    public final void f(d dVar, boolean z2) {
        g gVar = this.f1119i;
        int i2 = gVar.f3153h0;
        if (i2 > 0 || gVar.f3154i0 > 0) {
            if (z2) {
                gVar.f3155j0 = gVar.f3154i0;
                gVar.f3156k0 = i2;
            } else {
                gVar.f3155j0 = i2;
                gVar.f3156k0 = gVar.f3154i0;
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:100:0x015b  */
    /* JADX WARN: Code duplicated, block: B:102:0x0161  */
    /* JADX WARN: Code duplicated, block: B:104:0x0166 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:105:0x0168  */
    /* JADX WARN: Code duplicated, block: B:109:0x0170  */
    /* JADX WARN: Code duplicated, block: B:112:0x0178  */
    /* JADX WARN: Code duplicated, block: B:118:0x0184  */
    /* JADX WARN: Code duplicated, block: B:127:0x0197 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:128:0x0199  */
    /* JADX WARN: Code duplicated, block: B:129:0x01a5  */
    /* JADX WARN: Code duplicated, block: B:134:0x01b7  */
    /* JADX WARN: Code duplicated, block: B:143:0x01cf  */
    /* JADX WARN: Code duplicated, block: B:146:0x01d6  */
    /* JADX WARN: Code duplicated, block: B:148:0x01d9  */
    /* JADX WARN: Code duplicated, block: B:150:0x01e2  */
    /* JADX WARN: Code duplicated, block: B:153:0x01eb  */
    /* JADX WARN: Code duplicated, block: B:161:0x0205  */
    /* JADX WARN: Code duplicated, block: B:166:0x0219  */
    /* JADX WARN: Code duplicated, block: B:171:0x0237  */
    /* JADX WARN: Code duplicated, block: B:173:0x023d A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:174:0x023f  */
    /* JADX WARN: Code duplicated, block: B:179:0x024f  */
    /* JADX WARN: Code duplicated, block: B:181:0x0255 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:182:0x0257  */
    /* JADX WARN: Code duplicated, block: B:187:0x026b  */
    /* JADX WARN: Code duplicated, block: B:191:0x0274  */
    /* JADX WARN: Code duplicated, block: B:192:0x0276  */
    /* JADX WARN: Code duplicated, block: B:198:0x02a3 A[PHI: r27 r29 r30 r31 r32 r33 r34 r35 r36 r37
      0x02a3: PHI (r27v1 int) = (r27v0 int), (r27v3 int), (r27v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r29v1 int[]) = (r29v0 int[]), (r29v3 int[]), (r29v4 int[]) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r30v1 int) = (r30v0 int), (r30v3 int), (r30v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r31v1 int) = (r31v0 int), (r31v3 int), (r31v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r32v1 int) = (r32v0 int), (r32v3 int), (r32v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r33v1 int) = (r33v0 int), (r33v3 int), (r33v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r34v1 int) = (r34v0 int), (r34v3 int), (r34v4 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r35v1 char) = (r35v0 char), (r35v3 char), (r35v4 char) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r36v1 int) = (r36v0 int), (r36v4 int), (r36v10 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]
      0x02a3: PHI (r37v1 int) = (r37v0 int), (r37v4 int), (r37v10 int) binds: [B:299:0x051e, B:297:0x04fd, B:197:0x0291] A[DONT_GENERATE, DONT_INLINE]] */
    /* JADX WARN: Code duplicated, block: B:199:0x02a6  */
    /* JADX WARN: Code duplicated, block: B:202:0x02b2  */
    /* JADX WARN: Code duplicated, block: B:204:0x02e8  */
    /* JADX WARN: Code duplicated, block: B:206:0x02ee  */
    /* JADX WARN: Code duplicated, block: B:208:0x02fe  */
    /* JADX WARN: Code duplicated, block: B:225:0x0323  */
    /* JADX WARN: Code duplicated, block: B:227:0x0357  */
    /* JADX WARN: Code duplicated, block: B:229:0x0360  */
    /* JADX WARN: Code duplicated, block: B:233:0x037b  */
    /* JADX WARN: Code duplicated, block: B:235:0x0385  */
    /* JADX WARN: Code duplicated, block: B:237:0x0394  */
    /* JADX WARN: Code duplicated, block: B:254:0x03b9  */
    /* JADX WARN: Code duplicated, block: B:256:0x03e1  */
    /* JADX WARN: Code duplicated, block: B:258:0x03e7  */
    /* JADX WARN: Code duplicated, block: B:266:0x0414  */
    /* JADX WARN: Code duplicated, block: B:271:0x041d  */
    /* JADX WARN: Code duplicated, block: B:273:0x0425  */
    /* JADX WARN: Code duplicated, block: B:274:0x042f  */
    /* JADX WARN: Code duplicated, block: B:278:0x044c  */
    /* JADX WARN: Code duplicated, block: B:280:0x0458  */
    /* JADX WARN: Code duplicated, block: B:282:0x045c  */
    /* JADX WARN: Code duplicated, block: B:283:0x046e  */
    /* JADX WARN: Code duplicated, block: B:286:0x04a0  */
    /* JADX WARN: Code duplicated, block: B:288:0x04a8  */
    /* JADX WARN: Code duplicated, block: B:290:0x04ae  */
    /* JADX WARN: Code duplicated, block: B:291:0x04be  */
    /* JADX WARN: Code duplicated, block: B:294:0x04ee  */
    /* JADX WARN: Code duplicated, block: B:298:0x0504  */
    /* JADX WARN: Code duplicated, block: B:301:0x0522  */
    /* JADX WARN: Code duplicated, block: B:303:0x0528  */
    /* JADX WARN: Code duplicated, block: B:304:0x053e  */
    /* JADX WARN: Code duplicated, block: B:307:0x0581 A[LOOP:14: B:306:0x057f->B:307:0x0581, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:311:0x05aa  */
    /* JADX WARN: Code duplicated, block: B:312:0x05af A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:313:0x05b1  */
    /* JADX WARN: Code duplicated, block: B:315:0x05ba A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:316:0x05bc  */
    /* JADX WARN: Code duplicated, block: B:317:0x05be  */
    /* JADX WARN: Code duplicated, block: B:319:0x05c3  */
    /* JADX WARN: Code duplicated, block: B:320:0x05c6 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:321:0x05c8  */
    /* JADX WARN: Code duplicated, block: B:322:0x05cf A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:323:0x05d1  */
    /* JADX WARN: Code duplicated, block: B:324:0x05d3  */
    /* JADX WARN: Code duplicated, block: B:327:0x05e2  */
    /* JADX WARN: Code duplicated, block: B:328:0x05e5  */
    /* JADX WARN: Code duplicated, block: B:338:0x00d4 A[EDGE_INSN: B:338:0x00d4->B:63:0x00d4 BREAK  A[LOOP:1: B:57:0x00c0->B:62:0x00d0], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:340:0x00d0 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:343:0x00f2 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:344:0x0155 A[EDGE_INSN: B:344:0x0155->B:98:0x0155 BREAK  A[LOOP:3: B:86:0x0137->B:97:0x0150], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:345:0x0155 A[EDGE_INSN: B:345:0x0155->B:98:0x0155 BREAK  A[LOOP:3: B:86:0x0137->B:97:0x0150], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:347:0x0150 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:359:0x0248 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:362:0x0260 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:364:0x017e A[EDGE_INSN: B:364:0x017e->B:114:0x017e BREAK  A[LOOP:9: B:103:0x0164->B:113:0x017b], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:366:0x017b A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:41:0x009c  */
    /* JADX WARN: Code duplicated, block: B:44:0x00a2  */
    /* JADX WARN: Code duplicated, block: B:46:0x00a6  */
    /* JADX WARN: Code duplicated, block: B:49:0x00ac  */
    /* JADX WARN: Code duplicated, block: B:50:0x00af  */
    /* JADX WARN: Code duplicated, block: B:52:0x00b3  */
    /* JADX WARN: Code duplicated, block: B:55:0x00b9  */
    /* JADX WARN: Code duplicated, block: B:59:0x00c6  */
    /* JADX WARN: Code duplicated, block: B:61:0x00ce  */
    /* JADX WARN: Code duplicated, block: B:64:0x00d6  */
    /* JADX WARN: Code duplicated, block: B:67:0x00e0  */
    /* JADX WARN: Code duplicated, block: B:69:0x00ee  */
    /* JADX WARN: Code duplicated, block: B:73:0x00ff  */
    /* JADX WARN: Code duplicated, block: B:76:0x010f  */
    /* JADX WARN: Code duplicated, block: B:78:0x0112  */
    /* JADX WARN: Code duplicated, block: B:80:0x0115  */
    /* JADX WARN: Code duplicated, block: B:81:0x012c  */
    /* JADX WARN: Code duplicated, block: B:83:0x0130  */
    /* JADX WARN: Code duplicated, block: B:85:0x0134  */
    /* JADX WARN: Code duplicated, block: B:88:0x013b A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:89:0x013d  */
    /* JADX WARN: Code duplicated, block: B:93:0x0145  */
    /* JADX WARN: Code duplicated, block: B:96:0x014d  */
    /* JADX WARN: Code duplicated, block: B:99:0x0157  */
    /* JADX WARN: Multi-variable type inference failed */
    @Override // p036v.r
    public final void h(g gVar, int i2, int i3) {
        int i4;
        int i5;
        int i6;
        int i7;
        int[] iArr;
        int i8;
        int i9;
        d[] dVarArr;
        int i10;
        int i11;
        int i12;
        int i13;
        int i14;
        int i15;
        d[] dVarArr2;
        int i16;
        ArrayList arrayList;
        int[] iArr2;
        int i17;
        int i18;
        int i19;
        int i20;
        int i21;
        int i22;
        int i23;
        int i24;
        char c2;
        int i25;
        int i26;
        f fVar;
        int i27;
        char c3;
        int i28;
        int i29;
        int i30;
        int iMin;
        int iMin2;
        boolean z2;
        char c4;
        int i31;
        int i32;
        int i33;
        f fVar2;
        int i34;
        f fVar3;
        int i35;
        int i36;
        int i37;
        d dVar;
        int i38;
        int iC;
        boolean z3;
        d[] dVarArr3;
        int i39;
        int i40;
        int size;
        int i41;
        int i42;
        int i43;
        int i44;
        int[] iArr3;
        boolean z4;
        c cVar;
        c cVar2;
        c cVar3;
        c cVar4;
        c cVar5;
        c cVar6;
        int i45;
        int i46;
        int i47;
        c cVar7;
        f fVar4;
        int iD;
        int iC2;
        int i48;
        f fVar5;
        f fVar6;
        int i49;
        int i50;
        d dVar2;
        int i51;
        int iD2;
        boolean z5;
        int i52;
        int i53;
        d dVar3;
        int i54;
        int i55;
        int iCeil;
        int iCeil2;
        int i56;
        int i57;
        int i58;
        d dVar4;
        int iC3;
        boolean z6;
        d[] dVarArr4;
        d[] dVarArr5;
        int i59;
        int i60;
        int iD3;
        int i61;
        int iC4;
        d dVar5;
        d dVar6;
        int i62;
        int i63;
        int i64;
        d dVar7;
        int i65;
        d dVar8;
        d dVar9;
        int i66;
        int i67;
        int i68;
        d dVar10;
        int iD4;
        int i69;
        d dVar11;
        int mode = View.MeasureSpec.getMode(i2);
        int size2 = View.MeasureSpec.getSize(i2);
        int mode2 = View.MeasureSpec.getMode(i3);
        int size3 = View.MeasureSpec.getSize(i3);
        if (gVar == null) {
            setMeasuredDimension(0, 0);
            return;
        }
        if (gVar.f3176e0 <= 0) {
            i4 = gVar.f3155j0;
            i5 = gVar.f3156k0;
            i6 = gVar.f3152f0;
            i7 = gVar.g0;
            iArr = new int[2];
            i8 = (size2 - i4) - i5;
            i9 = gVar.f3145I0;
            if (i9 == 1) {
                i8 = (size3 - i6) - i7;
            }
            if (i9 == 0) {
                if (gVar.f3162q0 == -1) {
                    gVar.f3162q0 = 0;
                }
                if (gVar.f3163r0 == -1) {
                    gVar.f3163r0 = 0;
                }
            } else {
                if (gVar.f3162q0 == -1) {
                    gVar.f3162q0 = 0;
                }
                if (gVar.f3163r0 == -1) {
                    gVar.f3163r0 = 0;
                }
            }
            dVarArr = gVar.f3175d0;
            i10 = 0;
            i11 = 0;
            while (true) {
                i12 = gVar.f3176e0;
                if (i10 < i12) {
                    break;
                }
                if (gVar.f3175d0[i10].f3078V == 8) {
                    i11++;
                }
                i10++;
            }
            if (i11 > 0) {
                dVarArr = new d[i12 - i11];
                i69 = 0;
                i15 = 0;
                while (i69 < gVar.f3176e0) {
                    dVar11 = gVar.f3175d0[i69];
                    int i70 = i7;
                    int i71 = i6;
                    if (dVar11.f3078V != 8) {
                        dVarArr[i15] = dVar11;
                        i15++;
                    }
                    i69++;
                    i7 = i70;
                    i6 = i71;
                }
                i13 = i7;
                i14 = i6;
            } else {
                i13 = i7;
                i14 = i6;
                i15 = i12;
            }
            dVarArr2 = dVarArr;
            gVar.f3150N0 = dVarArr2;
            gVar.f3151O0 = i15;
            i16 = gVar.f3143G0;
            arrayList = gVar.f3146J0;
            if (i16 != 0) {
                if (i16 != 1) {
                    c4 = 1;
                    i31 = i5;
                    i32 = i4;
                    i22 = size3;
                    i33 = gVar.f3145I0;
                    if (i15 == 0) {
                        arrayList.clear();
                        i34 = i8;
                        iArr2 = iArr;
                        i23 = i13;
                        i24 = i14;
                        i17 = i31;
                        i18 = i32;
                        i21 = mode2;
                        c2 = 1;
                        fVar2 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i34);
                        arrayList.add(fVar2);
                        if (i33 == 0) {
                            i49 = 0;
                            i36 = 0;
                            i50 = 0;
                            while (i49 < i15) {
                                dVar2 = dVarArr2[i49];
                                i51 = i34;
                                iD2 = gVar.D(dVar2, i51);
                                if (dVar2.f3087c0[0] == 3) {
                                    fVar6 = fVar2;
                                    i36++;
                                }
                                fVar6 = fVar2;
                                int i72 = i36;
                                z5 = (i50 != i51 || (gVar.f3139C0 + i50) + iD2 > i51) && fVar6.b != null;
                                if (!z5 && i49 > 0 && (i54 = gVar.f3144H0) > 0 && i49 % i54 == 0) {
                                    z5 = true;
                                }
                                if (z5) {
                                    i34 = i51;
                                    i53 = size2;
                                    i52 = mode;
                                    dVar3 = dVar2;
                                    f fVar7 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i34);
                                    fVar7.f3133n = i49;
                                    arrayList.add(fVar7);
                                    fVar6 = fVar7;
                                } else {
                                    i34 = i51;
                                    i52 = mode;
                                    i53 = size2;
                                    dVar3 = dVar2;
                                    if (i49 > 0) {
                                        i50 = gVar.f3139C0 + iD2 + i50;
                                    }
                                    fVar6.a(dVar3);
                                    i49++;
                                    i36 = i72;
                                    size2 = i53;
                                    mode = i52;
                                }
                                i50 = iD2;
                                fVar6.a(dVar3);
                                i49++;
                                i36 = i72;
                                size2 = i53;
                                mode = i52;
                            }
                            fVar6 = fVar2;
                            i19 = mode;
                            i20 = size2;
                        } else {
                            i19 = mode;
                            i20 = size2;
                            i35 = 0;
                            i36 = 0;
                            i37 = 0;
                            while (i35 < i15) {
                                dVar = dVarArr2[i35];
                                i38 = i34;
                                iC = gVar.C(dVar, i38);
                                if (dVar.f3087c0[1] == 3) {
                                    fVar3 = fVar2;
                                    i36++;
                                }
                                fVar3 = fVar2;
                                int i73 = i36;
                                z3 = (i37 != i38 || (gVar.f3140D0 + i37) + iC > i38) && fVar3.b != null;
                                if (!z3 && i35 > 0 && (i39 = gVar.f3144H0) > 0 && i35 % i39 == 0) {
                                    z3 = true;
                                }
                                if (z3) {
                                    dVarArr3 = dVarArr2;
                                    f fVar8 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i38);
                                    fVar8.f3133n = i35;
                                    arrayList.add(fVar8);
                                    fVar3 = fVar8;
                                } else {
                                    dVarArr3 = dVarArr2;
                                    if (i35 > 0) {
                                        i37 = gVar.f3140D0 + iC + i37;
                                    }
                                    fVar3.a(dVar);
                                    i35++;
                                    i36 = i73;
                                    dVarArr2 = dVarArr3;
                                    i34 = i38;
                                }
                                i37 = iC;
                                fVar3.a(dVar);
                                i35++;
                                i36 = i73;
                                dVarArr2 = dVarArr3;
                                i34 = i38;
                            }
                            fVar3 = fVar2;
                        }
                        i40 = i34;
                        size = arrayList.size();
                        i41 = gVar.f3155j0;
                        i42 = gVar.f3152f0;
                        i43 = gVar.f3156k0;
                        i44 = gVar.g0;
                        iArr3 = gVar.f3087c0;
                        if (iArr3[0] != 2 || iArr3[1] == 2) {
                            z4 = true;
                        } else {
                            z4 = false;
                        }
                        if (i36 > 0 && z4) {
                            for (i48 = 0; i48 < size; i48++) {
                                fVar5 = (f) arrayList.get(i48);
                                if (i33 == 0) {
                                    fVar5.e(i40 - fVar5.d());
                                } else {
                                    fVar5.e(i40 - fVar5.c());
                                }
                            }
                        }
                        cVar = gVar.f3058A;
                        cVar2 = gVar.f3108z;
                        cVar3 = gVar.f3106x;
                        cVar4 = gVar.f3107y;
                        cVar5 = cVar;
                        cVar6 = cVar2;
                        i45 = 0;
                        i46 = 0;
                        i47 = 0;
                        while (i45 < size) {
                            cVar7 = cVar;
                            fVar4 = (f) arrayList.get(i45);
                            if (i33 == 0) {
                                if (i45 < size - 1) {
                                    cVar5 = ((f) arrayList.get(i45 + 1)).b.f3107y;
                                    i44 = 0;
                                } else {
                                    i44 = gVar.g0;
                                    cVar5 = cVar7;
                                }
                                c cVar8 = fVar4.b.f3058A;
                                fVar4.f(i33, cVar3, cVar4, cVar6, cVar5, i41, i42, i43, i44, i40);
                                int iMax = Math.max(i46, fVar4.d());
                                iC2 = fVar4.c() + i47;
                                if (i45 > 0) {
                                    iC2 += gVar.f3140D0;
                                }
                                i47 = iC2;
                                i46 = iMax;
                                cVar4 = cVar8;
                                i42 = 0;
                            } else {
                                cVar2 = cVar2;
                                if (i45 < size - 1) {
                                    cVar6 = ((f) arrayList.get(i45 + 1)).b.f3106x;
                                    i43 = 0;
                                } else {
                                    i43 = gVar.f3156k0;
                                    cVar6 = cVar2;
                                }
                                c cVar9 = fVar4.b.f3108z;
                                fVar4.f(i33, cVar3, cVar4, cVar6, cVar5, i41, i42, i43, i44, i40);
                                iD = fVar4.d() + i46;
                                int iMax2 = Math.max(i47, fVar4.c());
                                if (i45 > 0) {
                                    iD += gVar.f3139C0;
                                }
                                i47 = iMax2;
                                i46 = iD;
                                cVar3 = cVar9;
                                i41 = 0;
                            }
                            i45++;
                            cVar = cVar7;
                            cVar2 = cVar2;
                        }
                        iArr2[0] = i46;
                        iArr2[1] = i47;
                    }
                    c3 = 0;
                } else if (i16 != 2) {
                    iArr2 = iArr;
                    i17 = i5;
                    i18 = i4;
                    i19 = mode;
                    i20 = size2;
                    i21 = mode2;
                    i22 = size3;
                    i23 = i13;
                    i24 = i14;
                    c3 = 0;
                    c2 = 1;
                } else {
                    i55 = gVar.f3145I0;
                    if (i55 == 0) {
                        i66 = gVar.f3144H0;
                        if (i66 <= 0) {
                            i67 = 0;
                            i68 = 0;
                            iCeil2 = 0;
                            while (true) {
                                i31 = i5;
                                if (i67 >= i15) {
                                    break;
                                }
                                if (i67 > 0) {
                                    i68 += gVar.f3139C0;
                                }
                                dVar10 = dVarArr2[i67];
                                if (dVar10 != null) {
                                    iD4 = gVar.D(dVar10, i8) + i68;
                                    if (iD4 > i8) {
                                        break;
                                    }
                                    iCeil2++;
                                    i68 = iD4;
                                }
                                i67++;
                                i5 = i31;
                            }
                        } else {
                            i31 = i5;
                            iCeil2 = i66;
                        }
                        iCeil = 0;
                    } else {
                        i31 = i5;
                        iCeil = gVar.f3144H0;
                        if (iCeil <= 0) {
                            i57 = 0;
                            i58 = 0;
                            for (i56 = 0; i56 < i15; i56++) {
                                if (i56 > 0) {
                                    i57 += gVar.f3140D0;
                                }
                                dVar4 = dVarArr2[i56];
                                if (dVar4 != null) {
                                    iC3 = gVar.C(dVar4, i8) + i57;
                                    if (iC3 > i8) {
                                        break;
                                    }
                                    i58++;
                                    i57 = iC3;
                                }
                            }
                            iCeil = i58;
                        }
                        iCeil2 = 0;
                    }
                    if (gVar.f3149M0 == null) {
                        gVar.f3149M0 = new int[2];
                    }
                    z6 = (iCeil != 0 && i55 == 1) || (iCeil2 == 0 && i55 == 0);
                    while (!z6) {
                        if (i55 == 0) {
                            iCeil = (int) Math.ceil(i15 / iCeil2);
                        } else {
                            iCeil2 = (int) Math.ceil(i15 / iCeil);
                        }
                        dVarArr4 = gVar.f3148L0;
                        if (dVarArr4 != null || dVarArr4.length < iCeil2) {
                            gVar.f3148L0 = new d[iCeil2];
                        } else {
                            Arrays.fill(dVarArr4, (Object) null);
                        }
                        dVarArr5 = gVar.f3147K0;
                        if (dVarArr5 != null || dVarArr5.length < iCeil) {
                            gVar.f3147K0 = new d[iCeil];
                        } else {
                            Arrays.fill(dVarArr5, (Object) null);
                        }
                        for (i59 = 0; i59 < iCeil2; i59++) {
                            i62 = 0;
                            while (i62 < iCeil) {
                                i63 = (i62 * iCeil2) + i59;
                                int i74 = i4;
                                if (i55 == 1) {
                                    i63 = (i59 * iCeil) + i62;
                                }
                                i64 = i63;
                                if (i64 >= dVarArr2.length && (dVar7 = dVarArr2[i64]) != null) {
                                    int iD5 = gVar.D(dVar7, i8);
                                    i65 = size3;
                                    dVar8 = gVar.f3148L0[i59];
                                    if (dVar8 != null || dVar8.l() < iD5) {
                                        gVar.f3148L0[i59] = dVar7;
                                    }
                                    int iC5 = gVar.C(dVar7, i8);
                                    dVar9 = gVar.f3147K0[i62];
                                    if (dVar9 != null || dVar9.i() < iC5) {
                                        gVar.f3147K0[i62] = dVar7;
                                    }
                                } else {
                                    i65 = size3;
                                }
                                i62++;
                                i4 = i74;
                                size3 = i65;
                            }
                        }
                        int i75 = i4;
                        int i76 = size3;
                        iD3 = 0;
                        for (i60 = 0; i60 < iCeil2; i60++) {
                            dVar6 = gVar.f3148L0[i60];
                            if (dVar6 == null) {
                                if (i60 > 0) {
                                    iD3 += gVar.f3139C0;
                                }
                                iD3 = gVar.D(dVar6, i8) + iD3;
                            }
                        }
                        iC4 = 0;
                        for (i61 = 0; i61 < iCeil; i61++) {
                            dVar5 = gVar.f3147K0[i61];
                            if (dVar5 == null) {
                                if (i61 > 0) {
                                    iC4 += gVar.f3140D0;
                                }
                                iC4 = gVar.C(dVar5, i8) + iC4;
                            }
                        }
                        iArr[0] = iD3;
                        iArr[1] = iC4;
                        if (i55 == 0) {
                            if (iD3 > i8 || iCeil2 <= 1) {
                                z6 = true;
                            } else {
                                iCeil2--;
                                z6 = z6;
                            }
                        } else if (iC4 > i8 || iCeil <= 1) {
                            z6 = true;
                        } else {
                            iCeil--;
                            z6 = z6;
                        }
                        i4 = i75;
                        size3 = i76;
                    }
                    i32 = i4;
                    i22 = size3;
                    c4 = 1;
                    int[] iArr4 = gVar.f3149M0;
                    iArr4[0] = iCeil2;
                    iArr4[1] = iCeil;
                }
                c2 = c4;
                iArr2 = iArr;
                i19 = mode;
                i20 = size2;
                i21 = mode2;
                i17 = i31;
                i23 = i13;
                i24 = i14;
                i18 = i32;
                c3 = 0;
            } else {
                iArr2 = iArr;
                i17 = i5;
                i18 = i4;
                i19 = mode;
                i20 = size2;
                i21 = mode2;
                i22 = size3;
                i23 = i13;
                i24 = i14;
                c2 = 1;
                i25 = i8;
                i26 = gVar.f3145I0;
                if (i15 == 0) {
                    c3 = 0;
                } else {
                    if (arrayList.size() == 0) {
                        fVar = new f(gVar, i26, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i25);
                        arrayList.add(fVar);
                    } else {
                        fVar = (f) arrayList.get(0);
                        fVar.f3124c = 0;
                        fVar.b = null;
                        fVar.f3131l = 0;
                        fVar.f3132m = 0;
                        fVar.f3133n = 0;
                        fVar.f3134o = 0;
                        fVar.f3135p = 0;
                        fVar.f(i26, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, gVar.f3155j0, gVar.f3152f0, gVar.f3156k0, gVar.g0, i25);
                    }
                    for (i27 = 0; i27 < i15; i27++) {
                        fVar.a(dVarArr2[i27]);
                    }
                    c3 = 0;
                    iArr2[0] = fVar.d();
                    iArr2[1] = fVar.c();
                }
            }
            i28 = iArr2[c3] + i18 + i17;
            i29 = iArr2[c2] + i24 + i23;
            i30 = i19;
            if (i30 == 1073741824) {
                iMin = i20;
            } else if (i30 == Integer.MIN_VALUE) {
                iMin = Math.min(i28, i20);
            } else if (i30 == 0) {
                iMin = i28;
            } else {
                iMin = 0;
            }
            if (i21 == 1073741824) {
                iMin2 = i22;
            } else if (i21 == -2147483648) {
                iMin2 = Math.min(i29, i22);
            } else if (i21 == 0) {
                iMin2 = i29;
            } else {
                iMin2 = 0;
            }
            gVar.f3158m0 = iMin;
            gVar.f3159n0 = iMin2;
            gVar.y(iMin);
            gVar.v(iMin2);
            if (gVar.f3176e0 > 0) {
                z2 = c2;
            } else {
                z2 = 0;
            }
            gVar.f3157l0 = z2;
        } else {
            d dVar12 = gVar.f3065I;
            p036v.f fVar9 = dVar12 != null ? ((e) dVar12).g0 : null;
            if (fVar9 == null) {
                gVar.f3158m0 = 0;
                gVar.f3159n0 = 0;
                gVar.f3157l0 = false;
            } else {
                for (int i77 = 0; i77 < gVar.f3176e0; i77++) {
                    d dVar13 = gVar.f3175d0[i77];
                    if (dVar13 != null && !(dVar13 instanceof h)) {
                        int iH = dVar13.h(0);
                        int iH2 = dVar13.h(1);
                        if (iH != 3 || dVar13.f3092j == 1 || iH2 != 3 || dVar13.f3093k == 1) {
                            if (iH == 3) {
                                iH = 2;
                            }
                            if (iH2 == 3) {
                                iH2 = 2;
                            }
                            b bVar = gVar.f3160o0;
                            bVar.f3201a = iH;
                            bVar.b = iH2;
                            bVar.f3202c = dVar13.l();
                            bVar.f3203d = dVar13.i();
                            fVar9.a(dVar13, bVar);
                            dVar13.y(bVar.f3204e);
                            dVar13.v(bVar.f);
                            int i78 = bVar.g;
                            dVar13.f3072P = i78;
                            dVar13.f3105w = i78 > 0;
                        }
                    }
                }
                i4 = gVar.f3155j0;
                i5 = gVar.f3156k0;
                i6 = gVar.f3152f0;
                i7 = gVar.g0;
                iArr = new int[2];
                i8 = (size2 - i4) - i5;
                i9 = gVar.f3145I0;
                if (i9 == 1) {
                    i8 = (size3 - i6) - i7;
                }
                if (i9 == 0) {
                    if (gVar.f3162q0 == -1) {
                        gVar.f3162q0 = 0;
                    }
                    if (gVar.f3163r0 == -1) {
                        gVar.f3163r0 = 0;
                    }
                } else {
                    if (gVar.f3162q0 == -1) {
                        gVar.f3162q0 = 0;
                    }
                    if (gVar.f3163r0 == -1) {
                        gVar.f3163r0 = 0;
                    }
                }
                dVarArr = gVar.f3175d0;
                i10 = 0;
                i11 = 0;
                while (true) {
                    i12 = gVar.f3176e0;
                    if (i10 < i12) {
                        break;
                        break;
                    } else {
                        if (gVar.f3175d0[i10].f3078V == 8) {
                            i11++;
                        }
                        i10++;
                    }
                }
                if (i11 > 0) {
                    dVarArr = new d[i12 - i11];
                    i69 = 0;
                    i15 = 0;
                    while (i69 < gVar.f3176e0) {
                        dVar11 = gVar.f3175d0[i69];
                        int i79 = i7;
                        int i710 = i6;
                        if (dVar11.f3078V != 8) {
                            dVarArr[i15] = dVar11;
                            i15++;
                        }
                        i69++;
                        i7 = i79;
                        i6 = i710;
                    }
                    i13 = i7;
                    i14 = i6;
                } else {
                    i13 = i7;
                    i14 = i6;
                    i15 = i12;
                }
                dVarArr2 = dVarArr;
                gVar.f3150N0 = dVarArr2;
                gVar.f3151O0 = i15;
                i16 = gVar.f3143G0;
                arrayList = gVar.f3146J0;
                if (i16 != 0) {
                    if (i16 != 1) {
                        c4 = 1;
                        i31 = i5;
                        i32 = i4;
                        i22 = size3;
                        i33 = gVar.f3145I0;
                        if (i15 == 0) {
                            arrayList.clear();
                            i34 = i8;
                            iArr2 = iArr;
                            i23 = i13;
                            i24 = i14;
                            i17 = i31;
                            i18 = i32;
                            i21 = mode2;
                            c2 = 1;
                            fVar2 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i34);
                            arrayList.add(fVar2);
                            if (i33 == 0) {
                                i49 = 0;
                                i36 = 0;
                                i50 = 0;
                                while (i49 < i15) {
                                    dVar2 = dVarArr2[i49];
                                    i51 = i34;
                                    iD2 = gVar.D(dVar2, i51);
                                    if (dVar2.f3087c0[0] == 3) {
                                        fVar6 = fVar2;
                                        i36++;
                                    }
                                    fVar6 = fVar2;
                                    int i711 = i36;
                                    if (i50 != i51) {
                                    }
                                    if (!z5) {
                                        z5 = true;
                                    }
                                    if (z5) {
                                        i34 = i51;
                                        i53 = size2;
                                        i52 = mode;
                                        dVar3 = dVar2;
                                        f fVar10 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i34);
                                        fVar10.f3133n = i49;
                                        arrayList.add(fVar10);
                                        fVar6 = fVar10;
                                    } else {
                                        i34 = i51;
                                        i52 = mode;
                                        i53 = size2;
                                        dVar3 = dVar2;
                                        if (i49 > 0) {
                                            i50 = gVar.f3139C0 + iD2 + i50;
                                        }
                                        fVar6.a(dVar3);
                                        i49++;
                                        i36 = i711;
                                        size2 = i53;
                                        mode = i52;
                                    }
                                    i50 = iD2;
                                    fVar6.a(dVar3);
                                    i49++;
                                    i36 = i711;
                                    size2 = i53;
                                    mode = i52;
                                }
                                fVar6 = fVar2;
                                i19 = mode;
                                i20 = size2;
                            } else {
                                i19 = mode;
                                i20 = size2;
                                i35 = 0;
                                i36 = 0;
                                i37 = 0;
                                while (i35 < i15) {
                                    dVar = dVarArr2[i35];
                                    i38 = i34;
                                    iC = gVar.C(dVar, i38);
                                    if (dVar.f3087c0[1] == 3) {
                                        fVar3 = fVar2;
                                        i36++;
                                    }
                                    fVar3 = fVar2;
                                    int i712 = i36;
                                    if (i37 != i38) {
                                    }
                                    if (!z3) {
                                        z3 = true;
                                    }
                                    if (z3) {
                                        dVarArr3 = dVarArr2;
                                        f fVar11 = new f(gVar, i33, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i38);
                                        fVar11.f3133n = i35;
                                        arrayList.add(fVar11);
                                        fVar3 = fVar11;
                                    } else {
                                        dVarArr3 = dVarArr2;
                                        if (i35 > 0) {
                                            i37 = gVar.f3140D0 + iC + i37;
                                        }
                                        fVar3.a(dVar);
                                        i35++;
                                        i36 = i712;
                                        dVarArr2 = dVarArr3;
                                        i34 = i38;
                                    }
                                    i37 = iC;
                                    fVar3.a(dVar);
                                    i35++;
                                    i36 = i712;
                                    dVarArr2 = dVarArr3;
                                    i34 = i38;
                                }
                                fVar3 = fVar2;
                            }
                            i40 = i34;
                            size = arrayList.size();
                            i41 = gVar.f3155j0;
                            i42 = gVar.f3152f0;
                            i43 = gVar.f3156k0;
                            i44 = gVar.g0;
                            iArr3 = gVar.f3087c0;
                            if (iArr3[0] != 2) {
                                z4 = true;
                            } else {
                                z4 = true;
                            }
                            if (i36 > 0) {
                                while (i48 < size) {
                                    fVar5 = (f) arrayList.get(i48);
                                    if (i33 == 0) {
                                        fVar5.e(i40 - fVar5.d());
                                    } else {
                                        fVar5.e(i40 - fVar5.c());
                                    }
                                }
                            }
                            cVar = gVar.f3058A;
                            cVar2 = gVar.f3108z;
                            cVar3 = gVar.f3106x;
                            cVar4 = gVar.f3107y;
                            cVar5 = cVar;
                            cVar6 = cVar2;
                            i45 = 0;
                            i46 = 0;
                            i47 = 0;
                            while (i45 < size) {
                                cVar7 = cVar;
                                fVar4 = (f) arrayList.get(i45);
                                if (i33 == 0) {
                                    if (i45 < size - 1) {
                                        cVar5 = ((f) arrayList.get(i45 + 1)).b.f3107y;
                                        i44 = 0;
                                    } else {
                                        i44 = gVar.g0;
                                        cVar5 = cVar7;
                                    }
                                    c cVar10 = fVar4.b.f3058A;
                                    fVar4.f(i33, cVar3, cVar4, cVar6, cVar5, i41, i42, i43, i44, i40);
                                    int iMax3 = Math.max(i46, fVar4.d());
                                    iC2 = fVar4.c() + i47;
                                    if (i45 > 0) {
                                        iC2 += gVar.f3140D0;
                                    }
                                    i47 = iC2;
                                    i46 = iMax3;
                                    cVar4 = cVar10;
                                    i42 = 0;
                                } else {
                                    cVar2 = cVar2;
                                    if (i45 < size - 1) {
                                        cVar6 = ((f) arrayList.get(i45 + 1)).b.f3106x;
                                        i43 = 0;
                                    } else {
                                        i43 = gVar.f3156k0;
                                        cVar6 = cVar2;
                                    }
                                    c cVar11 = fVar4.b.f3108z;
                                    fVar4.f(i33, cVar3, cVar4, cVar6, cVar5, i41, i42, i43, i44, i40);
                                    iD = fVar4.d() + i46;
                                    int iMax4 = Math.max(i47, fVar4.c());
                                    if (i45 > 0) {
                                        iD += gVar.f3139C0;
                                    }
                                    i47 = iMax4;
                                    i46 = iD;
                                    cVar3 = cVar11;
                                    i41 = 0;
                                }
                                i45++;
                                cVar = cVar7;
                                cVar2 = cVar2;
                            }
                            iArr2[0] = i46;
                            iArr2[1] = i47;
                        }
                        c3 = 0;
                    } else if (i16 != 2) {
                        iArr2 = iArr;
                        i17 = i5;
                        i18 = i4;
                        i19 = mode;
                        i20 = size2;
                        i21 = mode2;
                        i22 = size3;
                        i23 = i13;
                        i24 = i14;
                        c3 = 0;
                        c2 = 1;
                    } else {
                        i55 = gVar.f3145I0;
                        if (i55 == 0) {
                            i66 = gVar.f3144H0;
                            if (i66 <= 0) {
                                i67 = 0;
                                i68 = 0;
                                iCeil2 = 0;
                                while (true) {
                                    i31 = i5;
                                    if (i67 >= i15) {
                                        break;
                                        break;
                                    }
                                    if (i67 > 0) {
                                        i68 += gVar.f3139C0;
                                    }
                                    dVar10 = dVarArr2[i67];
                                    if (dVar10 != null) {
                                        iD4 = gVar.D(dVar10, i8) + i68;
                                        if (iD4 > i8) {
                                            break;
                                            break;
                                        } else {
                                            iCeil2++;
                                            i68 = iD4;
                                        }
                                    }
                                    i67++;
                                    i5 = i31;
                                }
                            } else {
                                i31 = i5;
                                iCeil2 = i66;
                            }
                            iCeil = 0;
                        } else {
                            i31 = i5;
                            iCeil = gVar.f3144H0;
                            if (iCeil <= 0) {
                                i57 = 0;
                                i58 = 0;
                                while (i56 < i15) {
                                    if (i56 > 0) {
                                        i57 += gVar.f3140D0;
                                    }
                                    dVar4 = dVarArr2[i56];
                                    if (dVar4 != null) {
                                        iC3 = gVar.C(dVar4, i8) + i57;
                                        if (iC3 > i8) {
                                            break;
                                            break;
                                        } else {
                                            i58++;
                                            i57 = iC3;
                                        }
                                    }
                                }
                                iCeil = i58;
                            }
                            iCeil2 = 0;
                        }
                        if (gVar.f3149M0 == null) {
                            gVar.f3149M0 = new int[2];
                        }
                        if (iCeil != 0) {
                        }
                        while (!z6) {
                            if (i55 == 0) {
                                iCeil = (int) Math.ceil(i15 / iCeil2);
                            } else {
                                iCeil2 = (int) Math.ceil(i15 / iCeil);
                            }
                            dVarArr4 = gVar.f3148L0;
                            if (dVarArr4 != null) {
                                gVar.f3148L0 = new d[iCeil2];
                            } else {
                                gVar.f3148L0 = new d[iCeil2];
                            }
                            dVarArr5 = gVar.f3147K0;
                            if (dVarArr5 != null) {
                                gVar.f3147K0 = new d[iCeil];
                            } else {
                                gVar.f3147K0 = new d[iCeil];
                            }
                            while (i59 < iCeil2) {
                                i62 = 0;
                                while (i62 < iCeil) {
                                    i63 = (i62 * iCeil2) + i59;
                                    int i713 = i4;
                                    if (i55 == 1) {
                                        i63 = (i59 * iCeil) + i62;
                                    }
                                    i64 = i63;
                                    if (i64 >= dVarArr2.length) {
                                        i65 = size3;
                                    } else {
                                        int iD6 = gVar.D(dVar7, i8);
                                        i65 = size3;
                                        dVar8 = gVar.f3148L0[i59];
                                        if (dVar8 != null) {
                                            gVar.f3148L0[i59] = dVar7;
                                        } else {
                                            gVar.f3148L0[i59] = dVar7;
                                        }
                                        int iC6 = gVar.C(dVar7, i8);
                                        dVar9 = gVar.f3147K0[i62];
                                        if (dVar9 != null) {
                                            gVar.f3147K0[i62] = dVar7;
                                        } else {
                                            gVar.f3147K0[i62] = dVar7;
                                        }
                                    }
                                    i62++;
                                    i4 = i713;
                                    size3 = i65;
                                }
                            }
                            int i714 = i4;
                            int i715 = size3;
                            iD3 = 0;
                            while (i60 < iCeil2) {
                                dVar6 = gVar.f3148L0[i60];
                                if (dVar6 == null) {
                                    if (i60 > 0) {
                                        iD3 += gVar.f3139C0;
                                    }
                                    iD3 = gVar.D(dVar6, i8) + iD3;
                                }
                            }
                            iC4 = 0;
                            while (i61 < iCeil) {
                                dVar5 = gVar.f3147K0[i61];
                                if (dVar5 == null) {
                                    if (i61 > 0) {
                                        iC4 += gVar.f3140D0;
                                    }
                                    iC4 = gVar.C(dVar5, i8) + iC4;
                                }
                            }
                            iArr[0] = iD3;
                            iArr[1] = iC4;
                            if (i55 == 0) {
                                if (iD3 > i8) {
                                }
                                z6 = true;
                            } else {
                                if (iC4 > i8) {
                                }
                                z6 = true;
                            }
                            i4 = i714;
                            size3 = i715;
                        }
                        i32 = i4;
                        i22 = size3;
                        c4 = 1;
                        int[] iArr5 = gVar.f3149M0;
                        iArr5[0] = iCeil2;
                        iArr5[1] = iCeil;
                    }
                    c2 = c4;
                    iArr2 = iArr;
                    i19 = mode;
                    i20 = size2;
                    i21 = mode2;
                    i17 = i31;
                    i23 = i13;
                    i24 = i14;
                    i18 = i32;
                    c3 = 0;
                } else {
                    iArr2 = iArr;
                    i17 = i5;
                    i18 = i4;
                    i19 = mode;
                    i20 = size2;
                    i21 = mode2;
                    i22 = size3;
                    i23 = i13;
                    i24 = i14;
                    c2 = 1;
                    i25 = i8;
                    i26 = gVar.f3145I0;
                    if (i15 == 0) {
                        c3 = 0;
                    } else {
                        if (arrayList.size() == 0) {
                            fVar = new f(gVar, i26, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, i25);
                            arrayList.add(fVar);
                        } else {
                            fVar = (f) arrayList.get(0);
                            fVar.f3124c = 0;
                            fVar.b = null;
                            fVar.f3131l = 0;
                            fVar.f3132m = 0;
                            fVar.f3133n = 0;
                            fVar.f3134o = 0;
                            fVar.f3135p = 0;
                            fVar.f(i26, gVar.f3106x, gVar.f3107y, gVar.f3108z, gVar.f3058A, gVar.f3155j0, gVar.f3152f0, gVar.f3156k0, gVar.g0, i25);
                        }
                        while (i27 < i15) {
                            fVar.a(dVarArr2[i27]);
                        }
                        c3 = 0;
                        iArr2[0] = fVar.d();
                        iArr2[1] = fVar.c();
                    }
                }
                i28 = iArr2[c3] + i18 + i17;
                i29 = iArr2[c2] + i24 + i23;
                i30 = i19;
                if (i30 == 1073741824) {
                    iMin = i20;
                } else if (i30 == Integer.MIN_VALUE) {
                    iMin = Math.min(i28, i20);
                } else if (i30 == 0) {
                    iMin = i28;
                } else {
                    iMin = 0;
                }
                if (i21 == 1073741824) {
                    iMin2 = i22;
                } else if (i21 == -2147483648) {
                    iMin2 = Math.min(i29, i22);
                } else if (i21 == 0) {
                    iMin2 = i29;
                } else {
                    iMin2 = 0;
                }
                gVar.f3158m0 = iMin;
                gVar.f3159n0 = iMin2;
                gVar.y(iMin);
                gVar.v(iMin2);
                if (gVar.f3176e0 > 0) {
                    z2 = c2;
                } else {
                    z2 = 0;
                }
                gVar.f3157l0 = z2;
            }
        }
        setMeasuredDimension(gVar.f3158m0, gVar.f3159n0);
    }

    @Override // p036v.c, android.view.View
    public final void onMeasure(int i2, int i3) {
        h(this.f1119i, i2, i3);
    }

    public void setFirstHorizontalBias(float f) {
        this.f1119i.f3169y0 = f;
        requestLayout();
    }

    public void setFirstHorizontalStyle(int i2) {
        this.f1119i.f3164s0 = i2;
        requestLayout();
    }

    public void setFirstVerticalBias(float f) {
        this.f1119i.f3170z0 = f;
        requestLayout();
    }

    public void setFirstVerticalStyle(int i2) {
        this.f1119i.f3165t0 = i2;
        requestLayout();
    }

    public void setHorizontalAlign(int i2) {
        this.f1119i.f3141E0 = i2;
        requestLayout();
    }

    public void setHorizontalBias(float f) {
        this.f1119i.f3167w0 = f;
        requestLayout();
    }

    public void setHorizontalGap(int i2) {
        this.f1119i.f3139C0 = i2;
        requestLayout();
    }

    public void setHorizontalStyle(int i2) {
        this.f1119i.f3162q0 = i2;
        requestLayout();
    }

    public void setMaxElementsWrap(int i2) {
        this.f1119i.f3144H0 = i2;
        requestLayout();
    }

    public void setOrientation(int i2) {
        this.f1119i.f3145I0 = i2;
        requestLayout();
    }

    public void setPadding(int i2) {
        g gVar = this.f1119i;
        gVar.f3152f0 = i2;
        gVar.g0 = i2;
        gVar.f3153h0 = i2;
        gVar.f3154i0 = i2;
        requestLayout();
    }

    public void setPaddingBottom(int i2) {
        this.f1119i.g0 = i2;
        requestLayout();
    }

    public void setPaddingLeft(int i2) {
        this.f1119i.f3155j0 = i2;
        requestLayout();
    }

    public void setPaddingRight(int i2) {
        this.f1119i.f3156k0 = i2;
        requestLayout();
    }

    public void setPaddingTop(int i2) {
        this.f1119i.f3152f0 = i2;
        requestLayout();
    }

    public void setVerticalAlign(int i2) {
        this.f1119i.f3142F0 = i2;
        requestLayout();
    }

    public void setVerticalBias(float f) {
        this.f1119i.f3168x0 = f;
        requestLayout();
    }

    public void setVerticalGap(int i2) {
        this.f1119i.f3140D0 = i2;
        requestLayout();
    }

    public void setVerticalStyle(int i2) {
        this.f1119i.f3163r0 = i2;
        requestLayout();
    }

    public void setWrapMode(int i2) {
        this.f1119i.f3143G0 = i2;
        requestLayout();
    }
}
