package androidx.recyclerview.widget;

import B.i;
import I0.E;
import K.J;
import L.g;
import P.e;
import Z.AbstractC0058z;
import Z.C0048o;
import Z.C0051s;
import Z.C0056x;
import Z.K;
import Z.L;
import Z.M;
import Z.S;
import Z.W;
import Z.X;
import Z.e0;
import Z.f0;
import Z.g0;
import Z.h0;
import Z.i0;
import android.content.Context;
import android.graphics.PointF;
import android.graphics.Rect;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityEvent;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.BitSet;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public class StaggeredGridLayoutManager extends L implements W {

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final i f1581B;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public final int f1582C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public boolean f1583D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public boolean f1584E;
    public h0 F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public final Rect f1585G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public final e0 f1586H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public final boolean f1587I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public int[] f1588J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public final E f1589K;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final int f1590p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final i0[] f1591q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final AbstractC0058z f1592r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final AbstractC0058z f1593s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final int f1594t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public int f1595u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final C0051s f1596v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public boolean f1597w;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final BitSet f1599y;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public boolean f1598x = false;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public int f1600z = -1;

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public int f1580A = Integer.MIN_VALUE;

    public StaggeredGridLayoutManager(Context context, AttributeSet attributeSet, int i2, int i3) {
        this.f1590p = -1;
        this.f1597w = false;
        i iVar = new i(6, false);
        this.f1581B = iVar;
        this.f1582C = 2;
        this.f1585G = new Rect();
        this.f1586H = new e0(this);
        this.f1587I = true;
        this.f1589K = new E(5, this);
        K kI = L.I(context, attributeSet, i2, i3);
        int i4 = kI.f656a;
        if (i4 != 0 && i4 != 1) {
            throw new IllegalArgumentException("invalid orientation.");
        }
        c(null);
        if (i4 != this.f1594t) {
            this.f1594t = i4;
            AbstractC0058z abstractC0058z = this.f1592r;
            this.f1592r = this.f1593s;
            this.f1593s = abstractC0058z;
            l0();
        }
        int i5 = kI.b;
        c(null);
        if (i5 != this.f1590p) {
            int[] iArr = (int[]) iVar.b;
            if (iArr != null) {
                Arrays.fill(iArr, -1);
            }
            iVar.f24c = null;
            l0();
            this.f1590p = i5;
            this.f1599y = new BitSet(this.f1590p);
            this.f1591q = new i0[this.f1590p];
            for (int i6 = 0; i6 < this.f1590p; i6++) {
                this.f1591q[i6] = new i0(this, i6);
            }
            l0();
        }
        boolean z2 = kI.f657c;
        c(null);
        h0 h0Var = this.F;
        if (h0Var != null && h0Var.f763n != z2) {
            h0Var.f763n = z2;
        }
        this.f1597w = z2;
        l0();
        C0051s c0051s = new C0051s();
        c0051s.f835a = true;
        c0051s.f = 0;
        c0051s.g = 0;
        this.f1596v = c0051s;
        this.f1592r = AbstractC0058z.a(this, this.f1594t);
        this.f1593s = AbstractC0058z.a(this, 1 - this.f1594t);
    }

    public static int d1(int i2, int i3, int i4) {
        if (i3 == 0 && i4 == 0) {
            return i2;
        }
        int mode = View.MeasureSpec.getMode(i2);
        return (mode == Integer.MIN_VALUE || mode == 1073741824) ? View.MeasureSpec.makeMeasureSpec(Math.max(0, (View.MeasureSpec.getSize(i2) - i3) - i4), mode) : i2;
    }

    public final int A0(int i2) {
        if (v() == 0) {
            return this.f1598x ? 1 : -1;
        }
        return (i2 < K0()) != this.f1598x ? -1 : 1;
    }

    public final boolean B0() {
        int iK0;
        if (v() != 0 && this.f1582C != 0 && this.g) {
            if (this.f1598x) {
                iK0 = L0();
                K0();
            } else {
                iK0 = K0();
                L0();
            }
            i iVar = this.f1581B;
            if (iK0 == 0 && P0() != null) {
                int[] iArr = (int[]) iVar.b;
                if (iArr != null) {
                    Arrays.fill(iArr, -1);
                }
                iVar.f24c = null;
                this.f = true;
                l0();
                return true;
            }
        }
        return false;
    }

    public final int C0(X x2) {
        if (v() == 0) {
            return 0;
        }
        AbstractC0058z abstractC0058z = this.f1592r;
        boolean z2 = !this.f1587I;
        return e.k(x2, abstractC0058z, H0(z2), G0(z2), this, this.f1587I);
    }

    public final int D0(X x2) {
        if (v() == 0) {
            return 0;
        }
        AbstractC0058z abstractC0058z = this.f1592r;
        boolean z2 = !this.f1587I;
        return e.l(x2, abstractC0058z, H0(z2), G0(z2), this, this.f1587I, this.f1598x);
    }

    public final int E0(X x2) {
        if (v() == 0) {
            return 0;
        }
        AbstractC0058z abstractC0058z = this.f1592r;
        boolean z2 = !this.f1587I;
        return e.m(x2, abstractC0058z, H0(z2), G0(z2), this, this.f1587I);
    }

    /* JADX WARN: Type inference failed for: r6v20 */
    /* JADX WARN: Type inference failed for: r6v3 */
    /* JADX WARN: Type inference failed for: r6v4, types: [boolean, int] */
    public final int F0(S s2, C0051s c0051s, X x2) {
        i0 i0Var;
        ?? r6;
        int i2;
        int i3;
        int iC;
        int iK;
        int iC2;
        int i4;
        int i5;
        int i6;
        int i7;
        int i8 = 0;
        int i9 = 1;
        this.f1599y.set(0, this.f1590p, true);
        C0051s c0051s2 = this.f1596v;
        int i10 = c0051s2.f840i ? c0051s.f838e == 1 ? Integer.MAX_VALUE : Integer.MIN_VALUE : c0051s.f838e == 1 ? c0051s.g + c0051s.b : c0051s.f - c0051s.b;
        int i11 = c0051s.f838e;
        for (int i12 = 0; i12 < this.f1590p; i12++) {
            if (!((ArrayList) this.f1591q[i12].f).isEmpty()) {
                c1(this.f1591q[i12], i11, i10);
            }
        }
        int iG = this.f1598x ? this.f1592r.g() : this.f1592r.k();
        boolean z2 = false;
        while (true) {
            int i13 = c0051s.f836c;
            if (((i13 < 0 || i13 >= x2.b()) ? i8 : i9) == 0 || (!c0051s2.f840i && this.f1599y.isEmpty())) {
                break;
            }
            View view = s2.i(c0051s.f836c, Long.MAX_VALUE).f706a;
            c0051s.f836c += c0051s.f837d;
            f0 f0Var = (f0) view.getLayoutParams();
            int iB = f0Var.f671a.b();
            i iVar = this.f1581B;
            int[] iArr = (int[]) iVar.b;
            int i14 = (iArr == null || iB >= iArr.length) ? -1 : iArr[iB];
            if (i14 == -1) {
                if (T0(c0051s.f838e)) {
                    i7 = this.f1590p - i9;
                    i6 = -1;
                    i5 = -1;
                } else {
                    i5 = i9;
                    i6 = this.f1590p;
                    i7 = i8;
                }
                i0 i0Var2 = null;
                if (c0051s.f838e == i9) {
                    int iK2 = this.f1592r.k();
                    int i15 = Integer.MAX_VALUE;
                    while (i7 != i6) {
                        i0 i0Var3 = this.f1591q[i7];
                        int iG2 = i0Var3.g(iK2);
                        if (iG2 < i15) {
                            i15 = iG2;
                            i0Var2 = i0Var3;
                        }
                        i7 += i5;
                    }
                } else {
                    int iG3 = this.f1592r.g();
                    int i16 = Integer.MIN_VALUE;
                    while (i7 != i6) {
                        i0 i0Var4 = this.f1591q[i7];
                        int i17 = i0Var4.i(iG3);
                        if (i17 > i16) {
                            i0Var2 = i0Var4;
                            i16 = i17;
                        }
                        i7 += i5;
                    }
                }
                i0Var = i0Var2;
                iVar.w(iB);
                ((int[]) iVar.b)[iB] = i0Var.f773e;
            } else {
                i0Var = this.f1591q[i14];
            }
            f0Var.f745e = i0Var;
            if (c0051s.f838e == 1) {
                r6 = 0;
                b(view, -1, false);
            } else {
                r6 = 0;
                b(view, 0, false);
            }
            if (this.f1594t == 1) {
                i2 = 1;
                R0(view, L.w(r6, this.f1595u, this.f667l, r6, ((ViewGroup.MarginLayoutParams) f0Var).width), L.w(true, this.f670o, this.f668m, D() + G(), ((ViewGroup.MarginLayoutParams) f0Var).height));
            } else {
                i2 = 1;
                R0(view, L.w(true, this.f669n, this.f667l, F() + E(), ((ViewGroup.MarginLayoutParams) f0Var).width), L.w(false, this.f1595u, this.f668m, 0, ((ViewGroup.MarginLayoutParams) f0Var).height));
            }
            if (c0051s.f838e == i2) {
                iC = i0Var.g(iG);
                i3 = this.f1592r.c(view) + iC;
            } else {
                i3 = i0Var.i(iG);
                iC = i3 - this.f1592r.c(view);
            }
            if (c0051s.f838e == 1) {
                i0 i0Var5 = f0Var.f745e;
                i0Var5.getClass();
                f0 f0Var2 = (f0) view.getLayoutParams();
                f0Var2.f745e = i0Var5;
                ArrayList arrayList = (ArrayList) i0Var5.f;
                arrayList.add(view);
                i0Var5.f771c = Integer.MIN_VALUE;
                if (arrayList.size() == 1) {
                    i0Var5.b = Integer.MIN_VALUE;
                }
                if (f0Var2.f671a.i() || f0Var2.f671a.l()) {
                    i0Var5.f772d = ((StaggeredGridLayoutManager) i0Var5.g).f1592r.c(view) + i0Var5.f772d;
                }
            } else {
                i0 i0Var6 = f0Var.f745e;
                i0Var6.getClass();
                f0 f0Var3 = (f0) view.getLayoutParams();
                f0Var3.f745e = i0Var6;
                ArrayList arrayList2 = (ArrayList) i0Var6.f;
                arrayList2.add(0, view);
                i0Var6.b = Integer.MIN_VALUE;
                if (arrayList2.size() == 1) {
                    i0Var6.f771c = Integer.MIN_VALUE;
                }
                if (f0Var3.f671a.i() || f0Var3.f671a.l()) {
                    i0Var6.f772d = ((StaggeredGridLayoutManager) i0Var6.g).f1592r.c(view) + i0Var6.f772d;
                }
            }
            if (Q0() && this.f1594t == 1) {
                iC2 = this.f1593s.g() - (((this.f1590p - 1) - i0Var.f773e) * this.f1595u);
                iK = iC2 - this.f1593s.c(view);
            } else {
                iK = this.f1593s.k() + (i0Var.f773e * this.f1595u);
                iC2 = this.f1593s.c(view) + iK;
            }
            if (this.f1594t == 1) {
                L.N(view, iK, iC, iC2, i3);
            } else {
                L.N(view, iC, iK, i3, iC2);
            }
            c1(i0Var, c0051s2.f838e, i10);
            V0(s2, c0051s2);
            if (c0051s2.f839h && view.hasFocusable()) {
                i4 = 0;
                this.f1599y.set(i0Var.f773e, false);
            } else {
                i4 = 0;
            }
            i8 = i4;
            i9 = 1;
            z2 = true;
        }
        int i18 = i8;
        if (!z2) {
            V0(s2, c0051s2);
        }
        int iK3 = c0051s2.f838e == -1 ? this.f1592r.k() - N0(this.f1592r.k()) : M0(this.f1592r.g()) - this.f1592r.g();
        return iK3 > 0 ? Math.min(c0051s.b, iK3) : i18;
    }

    public final View G0(boolean z2) {
        int iK = this.f1592r.k();
        int iG = this.f1592r.g();
        View view = null;
        for (int iV = v() - 1; iV >= 0; iV--) {
            View viewU = u(iV);
            int iE = this.f1592r.e(viewU);
            int iB = this.f1592r.b(viewU);
            if (iB > iK && iE < iG) {
                if (iB <= iG || !z2) {
                    return viewU;
                }
                if (view == null) {
                    view = viewU;
                }
            }
        }
        return view;
    }

    public final View H0(boolean z2) {
        int iK = this.f1592r.k();
        int iG = this.f1592r.g();
        int iV = v();
        View view = null;
        for (int i2 = 0; i2 < iV; i2++) {
            View viewU = u(i2);
            int iE = this.f1592r.e(viewU);
            if (this.f1592r.b(viewU) > iK && iE < iG) {
                if (iE >= iK || !z2) {
                    return viewU;
                }
                if (view == null) {
                    view = viewU;
                }
            }
        }
        return view;
    }

    public final void I0(S s2, X x2, boolean z2) {
        int iG;
        int iM0 = M0(Integer.MIN_VALUE);
        if (iM0 != Integer.MIN_VALUE && (iG = this.f1592r.g() - iM0) > 0) {
            int i2 = iG - (-Z0(-iG, s2, x2));
            if (!z2 || i2 <= 0) {
                return;
            }
            this.f1592r.p(i2);
        }
    }

    @Override // Z.L
    public final int J(S s2, X x2) {
        return this.f1594t == 0 ? this.f1590p : super.J(s2, x2);
    }

    public final void J0(S s2, X x2, boolean z2) {
        int iK;
        int iN0 = N0(Integer.MAX_VALUE);
        if (iN0 != Integer.MAX_VALUE && (iK = iN0 - this.f1592r.k()) > 0) {
            int iZ0 = iK - Z0(iK, s2, x2);
            if (!z2 || iZ0 <= 0) {
                return;
            }
            this.f1592r.p(-iZ0);
        }
    }

    public final int K0() {
        if (v() == 0) {
            return 0;
        }
        return L.H(u(0));
    }

    @Override // Z.L
    public final boolean L() {
        return this.f1582C != 0;
    }

    public final int L0() {
        int iV = v();
        if (iV == 0) {
            return 0;
        }
        return L.H(u(iV - 1));
    }

    public final int M0(int i2) {
        int iG = this.f1591q[0].g(i2);
        for (int i3 = 1; i3 < this.f1590p; i3++) {
            int iG2 = this.f1591q[i3].g(i2);
            if (iG2 > iG) {
                iG = iG2;
            }
        }
        return iG;
    }

    public final int N0(int i2) {
        int i3 = this.f1591q[0].i(i2);
        for (int i4 = 1; i4 < this.f1590p; i4++) {
            int i5 = this.f1591q[i4].i(i2);
            if (i5 < i3) {
                i3 = i5;
            }
        }
        return i3;
    }

    @Override // Z.L
    public final void O(int i2) {
        super.O(i2);
        for (int i3 = 0; i3 < this.f1590p; i3++) {
            i0 i0Var = this.f1591q[i3];
            int i4 = i0Var.b;
            if (i4 != Integer.MIN_VALUE) {
                i0Var.b = i4 + i2;
            }
            int i5 = i0Var.f771c;
            if (i5 != Integer.MIN_VALUE) {
                i0Var.f771c = i5 + i2;
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:21:0x0034  */
    /* JADX WARN: Code duplicated, block: B:22:0x0036  */
    /* JADX WARN: Code duplicated, block: B:25:0x003a  */
    /* JADX WARN: Code duplicated, block: B:27:0x0042  */
    /* JADX WARN: Code duplicated, block: B:30:0x0052 A[LOOP:0: B:26:0x0040->B:30:0x0052, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:32:0x0057  */
    /* JADX WARN: Code duplicated, block: B:35:0x0069  */
    /* JADX WARN: Code duplicated, block: B:38:0x0078 A[LOOP:1: B:34:0x0067->B:38:0x0078, LOOP_END] */
    /* JADX WARN: Code duplicated, block: B:41:0x007e  */
    /* JADX WARN: Code duplicated, block: B:43:0x0093  */
    /* JADX WARN: Code duplicated, block: B:44:0x00a1  */
    /* JADX WARN: Code duplicated, block: B:47:0x00ad  */
    /* JADX WARN: Code duplicated, block: B:49:0x00b0 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:51:0x00b3  */
    /* JADX WARN: Code duplicated, block: B:52:0x00ba  */
    /* JADX WARN: Code duplicated, block: B:53:0x00be  */
    /* JADX WARN: Code duplicated, block: B:55:0x00c3 A[RETURN] */
    /* JADX WARN: Code duplicated, block: B:56:0x00c4  */
    /* JADX WARN: Code duplicated, block: B:58:0x00c8  */
    /* JADX WARN: Code duplicated, block: B:59:0x00cd  */
    /* JADX WARN: Code duplicated, block: B:61:0x00d3  */
    /* JADX WARN: Code duplicated, block: B:64:0x0050 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:65:0x007b A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:66:0x007c A[EDGE_INSN: B:66:0x007c->B:40:0x007c BREAK  A[LOOP:1: B:34:0x0067->B:38:0x0078], SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:67:? A[RETURN, SYNTHETIC] */
    public final void O0(int i2, int i3, int i4) {
        int i5;
        int i6;
        i iVar;
        int[] iArr;
        int iL0;
        ArrayList arrayList;
        g0 g0Var;
        int size;
        int i7;
        int i8;
        int size2;
        g0 g0Var2;
        int iL1 = this.f1598x ? L0() : K0();
        if (i4 == 8) {
            if (i2 < i3) {
                i5 = i3 + 1;
            } else {
                i5 = i2 + 1;
                i6 = i3;
            }
            iVar = this.f1581B;
            iArr = (int[]) iVar.b;
            if (iArr != null && i6 < iArr.length) {
                arrayList = (ArrayList) iVar.f24c;
                if (arrayList == null) {
                    i8 = -1;
                } else {
                    g0Var = null;
                    if (arrayList != null) {
                        for (size2 = arrayList.size() - 1; size2 >= 0; size2--) {
                            g0Var2 = (g0) ((ArrayList) iVar.f24c).get(size2);
                            if (g0Var2.g == i6) {
                                g0Var = g0Var2;
                                break;
                            }
                        }
                    }
                    if (g0Var != null) {
                        ((ArrayList) iVar.f24c).remove(g0Var);
                    }
                    size = ((ArrayList) iVar.f24c).size();
                    i7 = 0;
                    while (true) {
                        if (i7 < size) {
                            i7 = -1;
                            break;
                        } else if (((g0) ((ArrayList) iVar.f24c).get(i7)).g >= i6) {
                            break;
                        } else {
                            i7++;
                        }
                    }
                    if (i7 != -1) {
                        g0 g0Var3 = (g0) ((ArrayList) iVar.f24c).get(i7);
                        ((ArrayList) iVar.f24c).remove(i7);
                        i8 = g0Var3.g;
                    } else {
                        i8 = -1;
                    }
                }
                if (i8 == -1) {
                    int[] iArr2 = (int[]) iVar.b;
                    Arrays.fill(iArr2, i6, iArr2.length, -1);
                    int length = ((int[]) iVar.b).length;
                } else {
                    Arrays.fill((int[]) iVar.b, i6, i8 + 1, -1);
                }
            }
            if (i4 != 1) {
                iVar.C(i2, i3);
            } else if (i4 != 2) {
                iVar.D(i2, i3);
            } else if (i4 == 8) {
                iVar.D(i2, 1);
                iVar.C(i3, 1);
            }
            if (i5 <= iL1) {
                return;
            }
            if (this.f1598x) {
                iL0 = K0();
            } else {
                iL0 = L0();
            }
            if (i6 <= iL0) {
                l0();
            }
        }
        i5 = i2 + i3;
        i6 = i2;
        iVar = this.f1581B;
        iArr = (int[]) iVar.b;
        if (iArr != null) {
            arrayList = (ArrayList) iVar.f24c;
            if (arrayList == null) {
                i8 = -1;
            } else {
                g0Var = null;
                if (arrayList != null) {
                    while (size2 >= 0) {
                        g0Var2 = (g0) ((ArrayList) iVar.f24c).get(size2);
                        if (g0Var2.g == i6) {
                            g0Var = g0Var2;
                            break;
                        }
                    }
                }
                if (g0Var != null) {
                    ((ArrayList) iVar.f24c).remove(g0Var);
                }
                size = ((ArrayList) iVar.f24c).size();
                i7 = 0;
                while (true) {
                    if (i7 < size) {
                        i7 = -1;
                        break;
                    } else {
                        if (((g0) ((ArrayList) iVar.f24c).get(i7)).g >= i6) {
                            break;
                            break;
                        }
                        i7++;
                    }
                }
                if (i7 != -1) {
                    g0 g0Var4 = (g0) ((ArrayList) iVar.f24c).get(i7);
                    ((ArrayList) iVar.f24c).remove(i7);
                    i8 = g0Var4.g;
                } else {
                    i8 = -1;
                }
            }
            if (i8 == -1) {
                int[] iArr3 = (int[]) iVar.b;
                Arrays.fill(iArr3, i6, iArr3.length, -1);
                int length2 = ((int[]) iVar.b).length;
            } else {
                Arrays.fill((int[]) iVar.b, i6, i8 + 1, -1);
            }
        }
        if (i4 != 1) {
            iVar.C(i2, i3);
        } else if (i4 != 2) {
            iVar.D(i2, i3);
        } else if (i4 == 8) {
            iVar.D(i2, 1);
            iVar.C(i3, 1);
        }
        if (i5 <= iL1) {
            return;
        }
        if (this.f1598x) {
            iL0 = K0();
        } else {
            iL0 = L0();
        }
        if (i6 <= iL0) {
            l0();
        }
    }

    @Override // Z.L
    public final void P(int i2) {
        super.P(i2);
        for (int i3 = 0; i3 < this.f1590p; i3++) {
            i0 i0Var = this.f1591q[i3];
            int i4 = i0Var.b;
            if (i4 != Integer.MIN_VALUE) {
                i0Var.b = i4 + i2;
            }
            int i5 = i0Var.f771c;
            if (i5 != Integer.MIN_VALUE) {
                i0Var.f771c = i5 + i2;
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:50:0x00fd  */
    /* JADX WARN: Code duplicated, block: B:51:0x00ff  */
    /* JADX WARN: Code duplicated, block: B:53:0x0102  */
    /* JADX WARN: Code duplicated, block: B:54:0x0104  */
    /* JADX WARN: Code duplicated, block: B:67:0x0107 A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:73:0x002c A[SYNTHETIC] */
    public final View P0() {
        boolean z2;
        boolean z3;
        int iV = v();
        int i2 = iV - 1;
        BitSet bitSet = new BitSet(this.f1590p);
        bitSet.set(0, this.f1590p, true);
        byte b = (this.f1594t == 1 && Q0()) ? (byte) 1 : (byte) -1;
        if (this.f1598x) {
            iV = -1;
        } else {
            i2 = 0;
        }
        int i3 = i2 < iV ? 1 : -1;
        while (i2 != iV) {
            View viewU = u(i2);
            f0 f0Var = (f0) viewU.getLayoutParams();
            if (bitSet.get(f0Var.f745e.f773e)) {
                i0 i0Var = f0Var.f745e;
                if (this.f1598x) {
                    int i4 = i0Var.f771c;
                    if (i4 == Integer.MIN_VALUE) {
                        i0Var.a();
                        i4 = i0Var.f771c;
                    }
                    if (i4 < this.f1592r.g()) {
                        ArrayList arrayList = (ArrayList) i0Var.f;
                        ((f0) ((View) arrayList.get(arrayList.size() - 1)).getLayoutParams()).getClass();
                        return viewU;
                    }
                    bitSet.clear(f0Var.f745e.f773e);
                } else {
                    int i5 = i0Var.b;
                    if (i5 == Integer.MIN_VALUE) {
                        View view = (View) ((ArrayList) i0Var.f).get(0);
                        f0 f0Var2 = (f0) view.getLayoutParams();
                        i0Var.b = ((StaggeredGridLayoutManager) i0Var.g).f1592r.e(view);
                        f0Var2.getClass();
                        i5 = i0Var.b;
                    }
                    if (i5 > this.f1592r.k()) {
                        ((f0) ((View) ((ArrayList) i0Var.f).get(0)).getLayoutParams()).getClass();
                        return viewU;
                    }
                    bitSet.clear(f0Var.f745e.f773e);
                }
            }
            i2 += i3;
            if (i2 != iV) {
                View viewU2 = u(i2);
                if (this.f1598x) {
                    int iB = this.f1592r.b(viewU);
                    int iB2 = this.f1592r.b(viewU2);
                    if (iB < iB2) {
                        return viewU;
                    }
                    if (iB == iB2) {
                        if (f0Var.f745e.f773e - ((f0) viewU2.getLayoutParams()).f745e.f773e < 0) {
                            z2 = true;
                        } else {
                            z2 = false;
                        }
                        if (b < 0) {
                            z3 = true;
                        } else {
                            z3 = false;
                        }
                        if (z2 != z3) {
                            return viewU;
                        }
                    } else {
                        continue;
                    }
                } else {
                    int iE = this.f1592r.e(viewU);
                    int iE2 = this.f1592r.e(viewU2);
                    if (iE > iE2) {
                        return viewU;
                    }
                    if (iE == iE2) {
                        if (f0Var.f745e.f773e - ((f0) viewU2.getLayoutParams()).f745e.f773e < 0) {
                            z2 = true;
                        } else {
                            z2 = false;
                        }
                        if (b < 0) {
                            z3 = true;
                        } else {
                            z3 = false;
                        }
                        if (z2 != z3) {
                            return viewU;
                        }
                    } else {
                        continue;
                    }
                }
            }
        }
        return null;
    }

    public final boolean Q0() {
        return C() == 1;
    }

    @Override // Z.L
    public final void R(RecyclerView recyclerView) {
        RecyclerView recyclerView2 = this.b;
        if (recyclerView2 != null) {
            recyclerView2.removeCallbacks(this.f1589K);
        }
        for (int i2 = 0; i2 < this.f1590p; i2++) {
            this.f1591q[i2].b();
        }
        recyclerView.requestLayout();
    }

    public final void R0(View view, int i2, int i3) {
        RecyclerView recyclerView = this.b;
        Rect rect = this.f1585G;
        if (recyclerView == null) {
            rect.set(0, 0, 0, 0);
        } else {
            rect.set(recyclerView.J(view));
        }
        f0 f0Var = (f0) view.getLayoutParams();
        int iD1 = d1(i2, ((ViewGroup.MarginLayoutParams) f0Var).leftMargin + rect.left, ((ViewGroup.MarginLayoutParams) f0Var).rightMargin + rect.right);
        int iD2 = d1(i3, ((ViewGroup.MarginLayoutParams) f0Var).topMargin + rect.top, ((ViewGroup.MarginLayoutParams) f0Var).bottomMargin + rect.bottom);
        if (u0(view, iD1, iD2, f0Var)) {
            view.measure(iD1, iD2);
        }
    }

    /* JADX WARN: Code duplicated, block: B:43:0x005b  */
    /* JADX WARN: Code duplicated, block: B:46:0x0063  */
    @Override // Z.L
    public final View S(View view, int i2, S s2, X x2) {
        View viewA;
        int i3;
        if (v() == 0) {
            return null;
        }
        RecyclerView recyclerView = this.b;
        if (recyclerView == null || (viewA = recyclerView.A(view)) == null || ((ArrayList) this.f659a.f461d).contains(viewA)) {
            viewA = null;
        }
        if (viewA == null) {
            return null;
        }
        Y0();
        if (i2 != 1) {
            if (i2 != 2) {
                if (i2 != 17) {
                    if (i2 != 33) {
                        if (i2 == 66 ? this.f1594t == 0 : !(i2 != 130 || this.f1594t != 1)) {
                            i3 = 1;
                        }
                    } else if (this.f1594t == 1) {
                        i3 = -1;
                    }
                    i3 = Integer.MIN_VALUE;
                } else if (this.f1594t == 0) {
                    i3 = -1;
                } else {
                    i3 = Integer.MIN_VALUE;
                }
            } else if (this.f1594t != 1 && Q0()) {
                i3 = -1;
            } else {
                i3 = 1;
            }
        } else if (this.f1594t != 1 && Q0()) {
            i3 = 1;
        } else {
            i3 = -1;
        }
        if (i3 == Integer.MIN_VALUE) {
            return null;
        }
        f0 f0Var = (f0) viewA.getLayoutParams();
        f0Var.getClass();
        i0 i0Var = f0Var.f745e;
        int iL0 = i3 == 1 ? L0() : K0();
        b1(iL0, x2);
        a1(i3);
        C0051s c0051s = this.f1596v;
        c0051s.f836c = c0051s.f837d + iL0;
        c0051s.b = (int) (this.f1592r.l() * 0.33333334f);
        c0051s.f839h = true;
        c0051s.f835a = false;
        F0(s2, c0051s, x2);
        this.f1583D = this.f1598x;
        View viewH = i0Var.h(iL0, i3);
        if (viewH != null && viewH != viewA) {
            return viewH;
        }
        if (T0(i3)) {
            for (int i4 = this.f1590p - 1; i4 >= 0; i4--) {
                View viewH2 = this.f1591q[i4].h(iL0, i3);
                if (viewH2 != null && viewH2 != viewA) {
                    return viewH2;
                }
            }
        } else {
            for (int i5 = 0; i5 < this.f1590p; i5++) {
                View viewH3 = this.f1591q[i5].h(iL0, i3);
                if (viewH3 != null && viewH3 != viewA) {
                    return viewH3;
                }
            }
        }
        boolean z2 = (this.f1597w ^ true) == (i3 == -1);
        View viewQ = q(z2 ? i0Var.c() : i0Var.d());
        if (viewQ != null && viewQ != viewA) {
            return viewQ;
        }
        if (T0(i3)) {
            for (int i6 = this.f1590p - 1; i6 >= 0; i6--) {
                if (i6 != i0Var.f773e) {
                    View viewQ2 = q(z2 ? this.f1591q[i6].c() : this.f1591q[i6].d());
                    if (viewQ2 != null && viewQ2 != viewA) {
                        return viewQ2;
                    }
                }
            }
        } else {
            for (int i7 = 0; i7 < this.f1590p; i7++) {
                View viewQ3 = q(z2 ? this.f1591q[i7].c() : this.f1591q[i7].d());
                if (viewQ3 != null && viewQ3 != viewA) {
                    return viewQ3;
                }
            }
        }
        return null;
    }

    /* JADX WARN: Code duplicated, block: B:114:0x01cf  */
    /* JADX WARN: Code duplicated, block: B:116:0x01da  */
    /* JADX WARN: Code duplicated, block: B:122:0x01ec  */
    /* JADX WARN: Code duplicated, block: B:124:0x01f7  */
    /* JADX WARN: Code duplicated, block: B:249:0x040f  */
    /* JADX WARN: Code duplicated, block: B:260:0x01ea A[SYNTHETIC] */
    /* JADX WARN: Code duplicated, block: B:264:0x01ea A[SYNTHETIC] */
    public final void S0(S s2, X x2, boolean z2) {
        boolean z3;
        h0 h0Var;
        int iV;
        int i2;
        int iH;
        int iH2;
        int iV2;
        int i3;
        h0 h0Var2 = this.F;
        e0 e0Var = this.f1586H;
        if (!(h0Var2 == null && this.f1600z == -1) && x2.b() == 0) {
            g0(s2);
            e0Var.a();
            return;
        }
        boolean z4 = (e0Var.f740e && this.f1600z == -1 && this.F == null) ? false : true;
        i iVar = this.f1581B;
        StaggeredGridLayoutManager staggeredGridLayoutManager = e0Var.g;
        if (z4) {
            e0Var.a();
            h0 h0Var3 = this.F;
            if (h0Var3 != null) {
                int i4 = h0Var3.f758i;
                if (i4 > 0) {
                    if (i4 == this.f1590p) {
                        for (int i5 = 0; i5 < this.f1590p; i5++) {
                            this.f1591q[i5].b();
                            h0 h0Var4 = this.F;
                            int iG = h0Var4.f759j[i5];
                            if (iG != Integer.MIN_VALUE) {
                                iG += h0Var4.f764o ? this.f1592r.g() : this.f1592r.k();
                            }
                            i0 i0Var = this.f1591q[i5];
                            i0Var.b = iG;
                            i0Var.f771c = iG;
                        }
                    } else {
                        h0Var3.f759j = null;
                        h0Var3.f758i = 0;
                        h0Var3.f760k = 0;
                        h0Var3.f761l = null;
                        h0Var3.f762m = null;
                        h0Var3.g = h0Var3.f757h;
                    }
                }
                h0 h0Var5 = this.F;
                this.f1584E = h0Var5.f765p;
                boolean z5 = h0Var5.f763n;
                c(null);
                h0 h0Var6 = this.F;
                if (h0Var6 != null && h0Var6.f763n != z5) {
                    h0Var6.f763n = z5;
                }
                this.f1597w = z5;
                l0();
                Y0();
                h0 h0Var7 = this.F;
                int i6 = h0Var7.g;
                if (i6 != -1) {
                    this.f1600z = i6;
                    e0Var.f738c = h0Var7.f764o;
                } else {
                    e0Var.f738c = this.f1598x;
                }
                if (h0Var7.f760k > 1) {
                    iVar.b = h0Var7.f761l;
                    iVar.f24c = h0Var7.f762m;
                }
            } else {
                Y0();
                e0Var.f738c = this.f1598x;
            }
            if (x2.g || (i3 = this.f1600z) == -1) {
                if (this.f1583D) {
                    int iB = x2.b();
                    iV2 = v() - 1;
                    while (true) {
                        if (iV2 < 0) {
                            iH2 = 0;
                            break;
                        }
                        iH2 = L.H(u(iV2));
                        if (iH2 < 0 && iH2 < iB) {
                            break;
                        } else {
                            iV2--;
                        }
                    }
                } else {
                    int iB2 = x2.b();
                    iV = v();
                    i2 = 0;
                    while (true) {
                        if (i2 >= iV) {
                            iH2 = 0;
                            break;
                        }
                        iH = L.H(u(i2));
                        if (iH < 0 && iH < iB2) {
                            iH2 = iH;
                            break;
                        }
                        i2++;
                    }
                }
                e0Var.f737a = iH2;
                e0Var.b = Integer.MIN_VALUE;
            } else if (i3 < 0 || i3 >= x2.b()) {
                this.f1600z = -1;
                this.f1580A = Integer.MIN_VALUE;
                if (this.f1583D) {
                    int iB3 = x2.b();
                    iV2 = v() - 1;
                    while (true) {
                        if (iV2 < 0) {
                            iH2 = 0;
                            break;
                        } else {
                            iH2 = L.H(u(iV2));
                            if (iH2 < 0) {
                            }
                            iV2--;
                        }
                    }
                } else {
                    int iB4 = x2.b();
                    iV = v();
                    i2 = 0;
                    while (true) {
                        if (i2 >= iV) {
                            iH2 = 0;
                            break;
                        } else {
                            iH = L.H(u(i2));
                            if (iH < 0) {
                            }
                            i2++;
                        }
                    }
                }
                e0Var.f737a = iH2;
                e0Var.b = Integer.MIN_VALUE;
            } else {
                h0 h0Var8 = this.F;
                if (h0Var8 == null || h0Var8.g == -1 || h0Var8.f758i < 1) {
                    View viewQ = q(this.f1600z);
                    if (viewQ != null) {
                        e0Var.f737a = this.f1598x ? L0() : K0();
                        if (this.f1580A != Integer.MIN_VALUE) {
                            if (e0Var.f738c) {
                                e0Var.b = (this.f1592r.g() - this.f1580A) - this.f1592r.b(viewQ);
                            } else {
                                e0Var.b = (this.f1592r.k() + this.f1580A) - this.f1592r.e(viewQ);
                            }
                        } else if (this.f1592r.c(viewQ) > this.f1592r.l()) {
                            e0Var.b = e0Var.f738c ? this.f1592r.g() : this.f1592r.k();
                        } else {
                            int iE = this.f1592r.e(viewQ) - this.f1592r.k();
                            if (iE < 0) {
                                e0Var.b = -iE;
                            } else {
                                int iG2 = this.f1592r.g() - this.f1592r.b(viewQ);
                                if (iG2 < 0) {
                                    e0Var.b = iG2;
                                } else {
                                    e0Var.b = Integer.MIN_VALUE;
                                }
                            }
                        }
                    } else {
                        int i7 = this.f1600z;
                        e0Var.f737a = i7;
                        int i8 = this.f1580A;
                        if (i8 == Integer.MIN_VALUE) {
                            boolean z6 = A0(i7) == 1;
                            e0Var.f738c = z6;
                            e0Var.b = z6 ? staggeredGridLayoutManager.f1592r.g() : staggeredGridLayoutManager.f1592r.k();
                        } else if (e0Var.f738c) {
                            e0Var.b = staggeredGridLayoutManager.f1592r.g() - i8;
                        } else {
                            e0Var.b = staggeredGridLayoutManager.f1592r.k() + i8;
                        }
                        e0Var.f739d = true;
                    }
                } else {
                    e0Var.b = Integer.MIN_VALUE;
                    e0Var.f737a = this.f1600z;
                }
            }
            e0Var.f740e = true;
        }
        if (this.F == null && this.f1600z == -1 && (e0Var.f738c != this.f1583D || Q0() != this.f1584E)) {
            int[] iArr = (int[]) iVar.b;
            if (iArr != null) {
                Arrays.fill(iArr, -1);
            }
            iVar.f24c = null;
            e0Var.f739d = true;
        }
        if (v() > 0 && ((h0Var = this.F) == null || h0Var.f758i < 1)) {
            if (e0Var.f739d) {
                for (int i9 = 0; i9 < this.f1590p; i9++) {
                    this.f1591q[i9].b();
                    int i10 = e0Var.b;
                    if (i10 != Integer.MIN_VALUE) {
                        i0 i0Var2 = this.f1591q[i9];
                        i0Var2.b = i10;
                        i0Var2.f771c = i10;
                    }
                }
            } else if (z4 || e0Var.f == null) {
                for (int i11 = 0; i11 < this.f1590p; i11++) {
                    i0 i0Var3 = this.f1591q[i11];
                    boolean z7 = this.f1598x;
                    int i12 = e0Var.b;
                    int iG3 = z7 ? i0Var3.g(Integer.MIN_VALUE) : i0Var3.i(Integer.MIN_VALUE);
                    i0Var3.b();
                    if (iG3 != Integer.MIN_VALUE) {
                        StaggeredGridLayoutManager staggeredGridLayoutManager2 = (StaggeredGridLayoutManager) i0Var3.g;
                        if ((!z7 || iG3 >= staggeredGridLayoutManager2.f1592r.g()) && (z7 || iG3 <= staggeredGridLayoutManager2.f1592r.k())) {
                            if (i12 != Integer.MIN_VALUE) {
                                iG3 += i12;
                            }
                            i0Var3.f771c = iG3;
                            i0Var3.b = iG3;
                        }
                    }
                }
                i0[] i0VarArr = this.f1591q;
                int length = i0VarArr.length;
                int[] iArr2 = e0Var.f;
                if (iArr2 == null || iArr2.length < length) {
                    e0Var.f = new int[staggeredGridLayoutManager.f1591q.length];
                }
                for (int i13 = 0; i13 < length; i13++) {
                    e0Var.f[i13] = i0VarArr[i13].i(Integer.MIN_VALUE);
                }
            } else {
                for (int i14 = 0; i14 < this.f1590p; i14++) {
                    i0 i0Var4 = this.f1591q[i14];
                    i0Var4.b();
                    int i15 = e0Var.f[i14];
                    i0Var4.b = i15;
                    i0Var4.f771c = i15;
                }
            }
        }
        p(s2);
        C0051s c0051s = this.f1596v;
        c0051s.f835a = false;
        int iL = this.f1593s.l();
        this.f1595u = iL / this.f1590p;
        View.MeasureSpec.makeMeasureSpec(iL, this.f1593s.i());
        b1(e0Var.f737a, x2);
        if (e0Var.f738c) {
            a1(-1);
            F0(s2, c0051s, x2);
            a1(1);
            c0051s.f836c = e0Var.f737a + c0051s.f837d;
            F0(s2, c0051s, x2);
        } else {
            a1(1);
            F0(s2, c0051s, x2);
            a1(-1);
            c0051s.f836c = e0Var.f737a + c0051s.f837d;
            F0(s2, c0051s, x2);
        }
        if (this.f1593s.i() != 1073741824) {
            int iV3 = v();
            float fMax = 0.0f;
            for (int i16 = 0; i16 < iV3; i16++) {
                View viewU = u(i16);
                float fC = this.f1593s.c(viewU);
                if (fC >= fMax) {
                    ((f0) viewU.getLayoutParams()).getClass();
                    fMax = Math.max(fMax, fC);
                }
            }
            int i17 = this.f1595u;
            int iRound = Math.round(fMax * this.f1590p);
            if (this.f1593s.i() == Integer.MIN_VALUE) {
                iRound = Math.min(iRound, this.f1593s.l());
            }
            this.f1595u = iRound / this.f1590p;
            View.MeasureSpec.makeMeasureSpec(iRound, this.f1593s.i());
            if (this.f1595u != i17) {
                for (int i18 = 0; i18 < iV3; i18++) {
                    View viewU2 = u(i18);
                    f0 f0Var = (f0) viewU2.getLayoutParams();
                    f0Var.getClass();
                    if (Q0() && this.f1594t == 1) {
                        int i19 = -((this.f1590p - 1) - f0Var.f745e.f773e);
                        viewU2.offsetLeftAndRight((this.f1595u * i19) - (i19 * i17));
                    } else {
                        int i20 = f0Var.f745e.f773e;
                        int i21 = this.f1595u * i20;
                        int i22 = i20 * i17;
                        if (this.f1594t == 1) {
                            viewU2.offsetLeftAndRight(i21 - i22);
                        } else {
                            viewU2.offsetTopAndBottom(i21 - i22);
                        }
                    }
                }
            }
        }
        if (v() > 0) {
            if (this.f1598x) {
                I0(s2, x2, true);
                J0(s2, x2, false);
            } else {
                J0(s2, x2, true);
                I0(s2, x2, false);
            }
        }
        if (z2 && !x2.g && this.f1582C != 0 && v() > 0 && P0() != null) {
            RecyclerView recyclerView = this.b;
            if (recyclerView != null) {
                recyclerView.removeCallbacks(this.f1589K);
            }
            z3 = B0();
        }
        if (x2.g) {
            e0Var.a();
        }
        this.f1583D = e0Var.f738c;
        this.f1584E = Q0();
        if (z3) {
            e0Var.a();
            S0(s2, x2, false);
        }
    }

    @Override // Z.L
    public final void T(AccessibilityEvent accessibilityEvent) {
        super.T(accessibilityEvent);
        if (v() > 0) {
            View viewH0 = H0(false);
            View viewG0 = G0(false);
            if (viewH0 == null || viewG0 == null) {
                return;
            }
            int iH = L.H(viewH0);
            int iH2 = L.H(viewG0);
            if (iH < iH2) {
                accessibilityEvent.setFromIndex(iH);
                accessibilityEvent.setToIndex(iH2);
            } else {
                accessibilityEvent.setFromIndex(iH2);
                accessibilityEvent.setToIndex(iH);
            }
        }
    }

    public final boolean T0(int i2) {
        if (this.f1594t == 0) {
            return (i2 == -1) != this.f1598x;
        }
        return ((i2 == -1) == this.f1598x) == Q0();
    }

    @Override // Z.L
    public final void U(S s2, X x2, View view, g gVar) {
        ViewGroup.LayoutParams layoutParams = view.getLayoutParams();
        if (!(layoutParams instanceof f0)) {
            V(view, gVar);
            return;
        }
        f0 f0Var = (f0) layoutParams;
        if (this.f1594t == 0) {
            i0 i0Var = f0Var.f745e;
            gVar.h(C.g.B(false, i0Var == null ? -1 : i0Var.f773e, 1, -1, -1));
        } else {
            i0 i0Var2 = f0Var.f745e;
            gVar.h(C.g.B(false, -1, -1, i0Var2 == null ? -1 : i0Var2.f773e, 1));
        }
    }

    public final void U0(int i2, X x2) {
        int iK0;
        int i3;
        if (i2 > 0) {
            iK0 = L0();
            i3 = 1;
        } else {
            iK0 = K0();
            i3 = -1;
        }
        C0051s c0051s = this.f1596v;
        c0051s.f835a = true;
        b1(iK0, x2);
        a1(i3);
        c0051s.f836c = iK0 + c0051s.f837d;
        c0051s.b = Math.abs(i2);
    }

    public final void V0(S s2, C0051s c0051s) {
        int iMin;
        if (!c0051s.f835a || c0051s.f840i) {
            return;
        }
        if (c0051s.b == 0) {
            if (c0051s.f838e == -1) {
                W0(s2, c0051s.g);
                return;
            } else {
                X0(s2, c0051s.f);
                return;
            }
        }
        int i2 = 1;
        if (c0051s.f838e == -1) {
            int i3 = c0051s.f;
            int i4 = this.f1591q[0].i(i3);
            while (i2 < this.f1590p) {
                int i5 = this.f1591q[i2].i(i3);
                if (i5 > i4) {
                    i4 = i5;
                }
                i2++;
            }
            int i6 = i3 - i4;
            W0(s2, i6 < 0 ? c0051s.g : c0051s.g - Math.min(i6, c0051s.b));
            return;
        }
        int i7 = c0051s.g;
        int iG = this.f1591q[0].g(i7);
        while (i2 < this.f1590p) {
            int iG2 = this.f1591q[i2].g(i7);
            if (iG2 < iG) {
                iG = iG2;
            }
            i2++;
        }
        int i8 = iG - c0051s.g;
        if (i8 < 0) {
            iMin = c0051s.f;
        } else {
            iMin = Math.min(i8, c0051s.b) + c0051s.f;
        }
        X0(s2, iMin);
    }

    @Override // Z.L
    public final void W(int i2, int i3) {
        O0(i2, i3, 1);
    }

    public final void W0(S s2, int i2) {
        for (int iV = v() - 1; iV >= 0; iV--) {
            View viewU = u(iV);
            if (this.f1592r.e(viewU) < i2 || this.f1592r.o(viewU) < i2) {
                return;
            }
            f0 f0Var = (f0) viewU.getLayoutParams();
            f0Var.getClass();
            if (((ArrayList) f0Var.f745e.f).size() == 1) {
                return;
            }
            i0 i0Var = f0Var.f745e;
            ArrayList arrayList = (ArrayList) i0Var.f;
            int size = arrayList.size();
            View view = (View) arrayList.remove(size - 1);
            f0 f0Var2 = (f0) view.getLayoutParams();
            f0Var2.f745e = null;
            if (f0Var2.f671a.i() || f0Var2.f671a.l()) {
                i0Var.f772d -= ((StaggeredGridLayoutManager) i0Var.g).f1592r.c(view);
            }
            if (size == 1) {
                i0Var.b = Integer.MIN_VALUE;
            }
            i0Var.f771c = Integer.MIN_VALUE;
            i0(viewU, s2);
        }
    }

    @Override // Z.L
    public final void X() {
        i iVar = this.f1581B;
        int[] iArr = (int[]) iVar.b;
        if (iArr != null) {
            Arrays.fill(iArr, -1);
        }
        iVar.f24c = null;
        l0();
    }

    public final void X0(S s2, int i2) {
        while (v() > 0) {
            View viewU = u(0);
            if (this.f1592r.b(viewU) > i2 || this.f1592r.n(viewU) > i2) {
                return;
            }
            f0 f0Var = (f0) viewU.getLayoutParams();
            f0Var.getClass();
            if (((ArrayList) f0Var.f745e.f).size() == 1) {
                return;
            }
            i0 i0Var = f0Var.f745e;
            ArrayList arrayList = (ArrayList) i0Var.f;
            View view = (View) arrayList.remove(0);
            f0 f0Var2 = (f0) view.getLayoutParams();
            f0Var2.f745e = null;
            if (arrayList.size() == 0) {
                i0Var.f771c = Integer.MIN_VALUE;
            }
            if (f0Var2.f671a.i() || f0Var2.f671a.l()) {
                i0Var.f772d -= ((StaggeredGridLayoutManager) i0Var.g).f1592r.c(view);
            }
            i0Var.b = Integer.MIN_VALUE;
            i0(viewU, s2);
        }
    }

    @Override // Z.L
    public final void Y(int i2, int i3) {
        O0(i2, i3, 8);
    }

    public final void Y0() {
        if (this.f1594t == 1 || !Q0()) {
            this.f1598x = this.f1597w;
        } else {
            this.f1598x = !this.f1597w;
        }
    }

    @Override // Z.L
    public final void Z(int i2, int i3) {
        O0(i2, i3, 2);
    }

    public final int Z0(int i2, S s2, X x2) {
        if (v() == 0 || i2 == 0) {
            return 0;
        }
        U0(i2, x2);
        C0051s c0051s = this.f1596v;
        int iF0 = F0(s2, c0051s, x2);
        if (c0051s.b >= iF0) {
            i2 = i2 < 0 ? -iF0 : iF0;
        }
        this.f1592r.p(-i2);
        this.f1583D = this.f1598x;
        c0051s.b = 0;
        V0(s2, c0051s);
        return i2;
    }

    @Override // Z.W
    public final PointF a(int i2) {
        int iA0 = A0(i2);
        PointF pointF = new PointF();
        if (iA0 == 0) {
            return null;
        }
        if (this.f1594t == 0) {
            pointF.x = iA0;
            pointF.y = 0.0f;
        } else {
            pointF.x = 0.0f;
            pointF.y = iA0;
        }
        return pointF;
    }

    @Override // Z.L
    public final void a0(int i2, int i3) {
        O0(i2, i3, 4);
    }

    public final void a1(int i2) {
        C0051s c0051s = this.f1596v;
        c0051s.f838e = i2;
        c0051s.f837d = this.f1598x != (i2 == -1) ? -1 : 1;
    }

    @Override // Z.L
    public final void b0(S s2, X x2) {
        S0(s2, x2, true);
    }

    public final void b1(int i2, X x2) {
        int iL;
        int iL2;
        int i3;
        C0051s c0051s = this.f1596v;
        boolean z2 = false;
        c0051s.b = 0;
        c0051s.f836c = i2;
        C0056x c0056x = this.f662e;
        if (!(c0056x != null && c0056x.f862e) || (i3 = x2.f688a) == -1) {
            iL = 0;
            iL2 = 0;
        } else {
            if (this.f1598x == (i3 < i2)) {
                iL = this.f1592r.l();
                iL2 = 0;
            } else {
                iL2 = this.f1592r.l();
                iL = 0;
            }
        }
        RecyclerView recyclerView = this.b;
        if (recyclerView == null || !recyclerView.g) {
            c0051s.g = this.f1592r.f() + iL;
            c0051s.f = -iL2;
        } else {
            c0051s.f = this.f1592r.k() - iL2;
            c0051s.g = this.f1592r.g() + iL;
        }
        c0051s.f839h = false;
        c0051s.f835a = true;
        if (this.f1592r.i() == 0 && this.f1592r.f() == 0) {
            z2 = true;
        }
        c0051s.f840i = z2;
    }

    @Override // Z.L
    public final void c(String str) {
        if (this.F == null) {
            super.c(str);
        }
    }

    @Override // Z.L
    public final void c0(X x2) {
        this.f1600z = -1;
        this.f1580A = Integer.MIN_VALUE;
        this.F = null;
        this.f1586H.a();
    }

    public final void c1(i0 i0Var, int i2, int i3) {
        int i4 = i0Var.f772d;
        int i5 = i0Var.f773e;
        if (i2 != -1) {
            int i6 = i0Var.f771c;
            if (i6 == Integer.MIN_VALUE) {
                i0Var.a();
                i6 = i0Var.f771c;
            }
            if (i6 - i4 >= i3) {
                this.f1599y.set(i5, false);
                return;
            }
            return;
        }
        int i7 = i0Var.b;
        if (i7 == Integer.MIN_VALUE) {
            View view = (View) ((ArrayList) i0Var.f).get(0);
            f0 f0Var = (f0) view.getLayoutParams();
            i0Var.b = ((StaggeredGridLayoutManager) i0Var.g).f1592r.e(view);
            f0Var.getClass();
            i7 = i0Var.b;
        }
        if (i7 + i4 <= i3) {
            this.f1599y.set(i5, false);
        }
    }

    @Override // Z.L
    public final boolean d() {
        return this.f1594t == 0;
    }

    @Override // Z.L
    public final void d0(Parcelable parcelable) {
        if (parcelable instanceof h0) {
            this.F = (h0) parcelable;
            l0();
        }
    }

    @Override // Z.L
    public final boolean e() {
        return this.f1594t == 1;
    }

    @Override // Z.L
    public final Parcelable e0() {
        int i2;
        int iK;
        int[] iArr;
        h0 h0Var = this.F;
        if (h0Var != null) {
            h0 h0Var2 = new h0();
            h0Var2.f758i = h0Var.f758i;
            h0Var2.g = h0Var.g;
            h0Var2.f757h = h0Var.f757h;
            h0Var2.f759j = h0Var.f759j;
            h0Var2.f760k = h0Var.f760k;
            h0Var2.f761l = h0Var.f761l;
            h0Var2.f763n = h0Var.f763n;
            h0Var2.f764o = h0Var.f764o;
            h0Var2.f765p = h0Var.f765p;
            h0Var2.f762m = h0Var.f762m;
            return h0Var2;
        }
        h0 h0Var3 = new h0();
        h0Var3.f763n = this.f1597w;
        h0Var3.f764o = this.f1583D;
        h0Var3.f765p = this.f1584E;
        i iVar = this.f1581B;
        if (iVar == null || (iArr = (int[]) iVar.b) == null) {
            h0Var3.f760k = 0;
        } else {
            h0Var3.f761l = iArr;
            h0Var3.f760k = iArr.length;
            h0Var3.f762m = (ArrayList) iVar.f24c;
        }
        if (v() > 0) {
            h0Var3.g = this.f1583D ? L0() : K0();
            View viewG0 = this.f1598x ? G0(true) : H0(true);
            h0Var3.f757h = viewG0 != null ? L.H(viewG0) : -1;
            int i3 = this.f1590p;
            h0Var3.f758i = i3;
            h0Var3.f759j = new int[i3];
            for (int i4 = 0; i4 < this.f1590p; i4++) {
                if (this.f1583D) {
                    i2 = this.f1591q[i4].g(Integer.MIN_VALUE);
                    if (i2 != Integer.MIN_VALUE) {
                        iK = this.f1592r.g();
                        i2 -= iK;
                    }
                } else {
                    i2 = this.f1591q[i4].i(Integer.MIN_VALUE);
                    if (i2 != Integer.MIN_VALUE) {
                        iK = this.f1592r.k();
                        i2 -= iK;
                    }
                }
                h0Var3.f759j[i4] = i2;
            }
        } else {
            h0Var3.g = -1;
            h0Var3.f757h = -1;
            h0Var3.f758i = 0;
        }
        return h0Var3;
    }

    @Override // Z.L
    public final boolean f(M m2) {
        return m2 instanceof f0;
    }

    @Override // Z.L
    public final void f0(int i2) {
        if (i2 == 0) {
            B0();
        }
    }

    @Override // Z.L
    public final void h(int i2, int i3, X x2, C0048o c0048o) {
        C0051s c0051s;
        int iG;
        int i4;
        if (this.f1594t != 0) {
            i2 = i3;
        }
        if (v() == 0 || i2 == 0) {
            return;
        }
        U0(i2, x2);
        int[] iArr = this.f1588J;
        if (iArr == null || iArr.length < this.f1590p) {
            this.f1588J = new int[this.f1590p];
        }
        int i5 = 0;
        int i6 = 0;
        while (true) {
            int i7 = this.f1590p;
            c0051s = this.f1596v;
            if (i5 >= i7) {
                break;
            }
            if (c0051s.f837d == -1) {
                iG = c0051s.f;
                i4 = this.f1591q[i5].i(iG);
            } else {
                iG = this.f1591q[i5].g(c0051s.g);
                i4 = c0051s.g;
            }
            int i8 = iG - i4;
            if (i8 >= 0) {
                this.f1588J[i6] = i8;
                i6++;
            }
            i5++;
        }
        Arrays.sort(this.f1588J, 0, i6);
        for (int i9 = 0; i9 < i6; i9++) {
            int i10 = c0051s.f836c;
            if (i10 < 0 || i10 >= x2.b()) {
                return;
            }
            c0048o.a(c0051s.f836c, this.f1588J[i9]);
            c0051s.f836c += c0051s.f837d;
        }
    }

    @Override // Z.L
    public final int j(X x2) {
        return C0(x2);
    }

    @Override // Z.L
    public final int k(X x2) {
        return D0(x2);
    }

    @Override // Z.L
    public final int l(X x2) {
        return E0(x2);
    }

    @Override // Z.L
    public final int m(X x2) {
        return C0(x2);
    }

    @Override // Z.L
    public final int m0(int i2, S s2, X x2) {
        return Z0(i2, s2, x2);
    }

    @Override // Z.L
    public final int n(X x2) {
        return D0(x2);
    }

    @Override // Z.L
    public final void n0(int i2) {
        h0 h0Var = this.F;
        if (h0Var != null && h0Var.g != i2) {
            h0Var.f759j = null;
            h0Var.f758i = 0;
            h0Var.g = -1;
            h0Var.f757h = -1;
        }
        this.f1600z = i2;
        this.f1580A = Integer.MIN_VALUE;
        l0();
    }

    @Override // Z.L
    public final int o(X x2) {
        return E0(x2);
    }

    @Override // Z.L
    public final int o0(int i2, S s2, X x2) {
        return Z0(i2, s2, x2);
    }

    @Override // Z.L
    public final M r() {
        return this.f1594t == 0 ? new f0(-2, -1) : new f0(-1, -2);
    }

    @Override // Z.L
    public final void r0(Rect rect, int i2, int i3) {
        int iG;
        int iG2;
        int i4 = this.f1590p;
        int iF = F() + E();
        int iD = D() + G();
        if (this.f1594t == 1) {
            int iHeight = rect.height() + iD;
            RecyclerView recyclerView = this.b;
            WeakHashMap weakHashMap = J.f401a;
            iG2 = L.g(i3, iHeight, recyclerView.getMinimumHeight());
            iG = L.g(i2, (this.f1595u * i4) + iF, this.b.getMinimumWidth());
        } else {
            int iWidth = rect.width() + iF;
            RecyclerView recyclerView2 = this.b;
            WeakHashMap weakHashMap2 = J.f401a;
            iG = L.g(i2, iWidth, recyclerView2.getMinimumWidth());
            iG2 = L.g(i3, (this.f1595u * i4) + iD, this.b.getMinimumHeight());
        }
        this.b.setMeasuredDimension(iG, iG2);
    }

    @Override // Z.L
    public final M s(Context context, AttributeSet attributeSet) {
        return new f0(context, attributeSet);
    }

    @Override // Z.L
    public final M t(ViewGroup.LayoutParams layoutParams) {
        return layoutParams instanceof ViewGroup.MarginLayoutParams ? new f0((ViewGroup.MarginLayoutParams) layoutParams) : new f0(layoutParams);
    }

    @Override // Z.L
    public final int x(S s2, X x2) {
        return this.f1594t == 1 ? this.f1590p : super.x(s2, x2);
    }

    @Override // Z.L
    public final void x0(RecyclerView recyclerView, int i2) {
        C0056x c0056x = new C0056x(recyclerView.getContext());
        c0056x.f859a = i2;
        y0(c0056x);
    }

    @Override // Z.L
    public final boolean z0() {
        return this.F == null;
    }
}
