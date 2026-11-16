package Z;

import android.os.Trace;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.Collections;
import java.util.concurrent.TimeUnit;

/* JADX INFO: renamed from: Z.q, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class RunnableC0050q implements Runnable {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final ThreadLocal f830e = new ThreadLocal();
    public static final C0047n f = new C0047n(0);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public ArrayList f831a;
    public long b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public long f832c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ArrayList f833d;

    public static a0 c(RecyclerView recyclerView, int i2, long j2) {
        int iM = recyclerView.f1547e.m();
        for (int i3 = 0; i3 < iM; i3++) {
            a0 a0VarI = RecyclerView.I(recyclerView.f1547e.l(i3));
            if (a0VarI.f707c == i2 && !a0VarI.g()) {
                return null;
            }
        }
        S s2 = recyclerView.b;
        try {
            recyclerView.P();
            a0 a0VarI2 = s2.i(i2, j2);
            if (a0VarI2 != null) {
                if (!a0VarI2.f() || a0VarI2.g()) {
                    s2.a(a0VarI2, false);
                } else {
                    s2.f(a0VarI2.f706a);
                }
            }
            return a0VarI2;
        } finally {
            recyclerView.Q(false);
        }
    }

    public final void a(RecyclerView recyclerView, int i2, int i3) {
        if (recyclerView.f1566p && this.b == 0) {
            this.b = recyclerView.getNanoTime();
            recyclerView.post(this);
        }
        C0048o c0048o = recyclerView.f1542b0;
        c0048o.f823a = i2;
        c0048o.b = i3;
    }

    /* JADX WARN: Code duplicated, block: B:70:0x0135  */
    public final void b(long j2) {
        C0049p c0049p;
        RecyclerView recyclerView;
        RecyclerView recyclerView2;
        C0049p c0049p2;
        ArrayList arrayList = this.f831a;
        int size = arrayList.size();
        int i2 = 0;
        for (int i3 = 0; i3 < size; i3++) {
            RecyclerView recyclerView3 = (RecyclerView) arrayList.get(i3);
            if (recyclerView3.getWindowVisibility() == 0) {
                C0048o c0048o = recyclerView3.f1542b0;
                c0048o.b(recyclerView3, false);
                i2 += c0048o.f825d;
            }
        }
        ArrayList arrayList2 = this.f833d;
        arrayList2.ensureCapacity(i2);
        int i4 = 0;
        for (int i5 = 0; i5 < size; i5++) {
            RecyclerView recyclerView4 = (RecyclerView) arrayList.get(i5);
            if (recyclerView4.getWindowVisibility() == 0) {
                C0048o c0048o2 = recyclerView4.f1542b0;
                int iAbs = Math.abs(c0048o2.b) + Math.abs(c0048o2.f823a);
                for (int i6 = 0; i6 < c0048o2.f825d * 2; i6 += 2) {
                    if (i4 >= arrayList2.size()) {
                        c0049p2 = new C0049p();
                        arrayList2.add(c0049p2);
                    } else {
                        c0049p2 = (C0049p) arrayList2.get(i4);
                    }
                    int[] iArr = c0048o2.f824c;
                    int i7 = iArr[i6 + 1];
                    c0049p2.f826a = i7 <= iAbs;
                    c0049p2.b = iAbs;
                    c0049p2.f827c = i7;
                    c0049p2.f828d = recyclerView4;
                    c0049p2.f829e = iArr[i6];
                    i4++;
                }
            }
        }
        Collections.sort(arrayList2, f);
        for (int i8 = 0; i8 < arrayList2.size() && (recyclerView = (c0049p = (C0049p) arrayList2.get(i8)).f828d) != null; i8++) {
            a0 a0VarC = c(recyclerView, c0049p.f829e, c0049p.f826a ? Long.MAX_VALUE : j2);
            if (a0VarC != null && a0VarC.b != null && a0VarC.f() && !a0VarC.g() && (recyclerView2 = (RecyclerView) a0VarC.b.get()) != null) {
                if (recyclerView2.f1578y && recyclerView2.f1547e.m() != 0) {
                    H h2 = recyclerView2.f1524H;
                    if (h2 != null) {
                        h2.e();
                    }
                    L l2 = recyclerView2.f1558l;
                    S s2 = recyclerView2.b;
                    if (l2 != null) {
                        l2.g0(s2);
                        recyclerView2.f1558l.h0(s2);
                    }
                    s2.f678a.clear();
                    s2.d();
                }
                C0048o c0048o3 = recyclerView2.f1542b0;
                c0048o3.b(recyclerView2, true);
                if (c0048o3.f825d != 0) {
                    try {
                        int i9 = G.h.f175a;
                        Trace.beginSection("RV Nested Prefetch");
                        X x2 = recyclerView2.f1544c0;
                        D d2 = recyclerView2.f1556k;
                        x2.f690d = 1;
                        x2.f691e = d2.a();
                        x2.g = false;
                        x2.f692h = false;
                        x2.f693i = false;
                        for (int i10 = 0; i10 < c0048o3.f825d * 2; i10 += 2) {
                            c(recyclerView2, c0048o3.f824c[i10], j2);
                        }
                        Trace.endSection();
                    } catch (Throwable th) {
                        int i11 = G.h.f175a;
                        Trace.endSection();
                        throw th;
                    }
                }
            }
            c0049p.f826a = false;
            c0049p.b = 0;
            c0049p.f827c = 0;
            c0049p.f828d = null;
            c0049p.f829e = 0;
        }
    }

    @Override // java.lang.Runnable
    public final void run() {
        try {
            int i2 = G.h.f175a;
            Trace.beginSection("RV Prefetch");
            ArrayList arrayList = this.f831a;
            if (arrayList.isEmpty()) {
                this.b = 0L;
                return;
            }
            int size = arrayList.size();
            long jMax = 0;
            for (int i3 = 0; i3 < size; i3++) {
                RecyclerView recyclerView = (RecyclerView) arrayList.get(i3);
                if (recyclerView.getWindowVisibility() == 0) {
                    jMax = Math.max(recyclerView.getDrawingTime(), jMax);
                }
            }
            if (jMax == 0) {
                this.b = 0L;
            } else {
                b(TimeUnit.MILLISECONDS.toNanos(jMax) + this.f832c);
                this.b = 0L;
            }
        } finally {
            this.b = 0L;
            int i4 = G.h.f175a;
            Trace.endSection();
        }
    }
}
