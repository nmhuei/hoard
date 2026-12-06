package Z;

import android.view.animation.BaseInterpolator;
import android.view.animation.Interpolator;
import android.widget.OverScroller;
import androidx.recyclerview.widget.RecyclerView;
import java.util.Arrays;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class Z implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f699a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public OverScroller f700c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public Interpolator f701d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f702e;
    public boolean f;
    public final /* synthetic */ RecyclerView g;

    public Z(RecyclerView recyclerView) {
        this.g = recyclerView;
        P.d dVar = RecyclerView.f1517u0;
        this.f701d = dVar;
        this.f702e = false;
        this.f = false;
        this.f700c = new OverScroller(recyclerView.getContext(), dVar);
    }

    public final void a() {
        if (this.f702e) {
            this.f = true;
            return;
        }
        RecyclerView recyclerView = this.g;
        recyclerView.removeCallbacks(this);
        WeakHashMap weakHashMap = K.J.f401a;
        recyclerView.postOnAnimation(this);
    }

    public final void b(int i2, int i3, int i4, BaseInterpolator baseInterpolator) {
        int iRound;
        RecyclerView recyclerView = this.g;
        if (i4 == Integer.MIN_VALUE) {
            int iAbs = Math.abs(i2);
            int iAbs2 = Math.abs(i3);
            boolean z2 = iAbs > iAbs2;
            int iSqrt = (int) Math.sqrt(0);
            int iSqrt2 = (int) Math.sqrt((i3 * i3) + (i2 * i2));
            int width = z2 ? recyclerView.getWidth() : recyclerView.getHeight();
            int i5 = width / 2;
            float f = width;
            float f2 = i5;
            float fSin = (((float) Math.sin((Math.min(1.0f, (iSqrt2 * 1.0f) / f) - 0.5f) * 0.47123894f)) * f2) + f2;
            if (iSqrt > 0) {
                iRound = Math.round(Math.abs(fSin / iSqrt) * 1000.0f) * 4;
            } else {
                if (!z2) {
                    iAbs = iAbs2;
                }
                iRound = (int) (((iAbs / f) + 1.0f) * 300.0f);
            }
            i4 = Math.min(iRound, 2000);
        }
        int i6 = i4;
        Interpolator interpolator = baseInterpolator;
        if (baseInterpolator == null) {
            interpolator = RecyclerView.f1517u0;
        }
        if (this.f701d != interpolator) {
            this.f701d = interpolator;
            this.f700c = new OverScroller(recyclerView.getContext(), interpolator);
        }
        this.b = 0;
        this.f699a = 0;
        recyclerView.setScrollState(2);
        this.f700c.startScroll(0, 0, i2, i3, i6);
        a();
    }

    @Override // java.lang.Runnable
    public final void run() {
        int i2;
        int i3;
        int i4;
        int i5;
        int i6;
        RecyclerView recyclerView = this.g;
        if (recyclerView.f1558l == null) {
            recyclerView.removeCallbacks(this);
            this.f700c.abortAnimation();
            return;
        }
        this.f = false;
        this.f702e = true;
        recyclerView.m();
        OverScroller overScroller = this.f700c;
        if (overScroller.computeScrollOffset()) {
            int currX = overScroller.getCurrX();
            int currY = overScroller.getCurrY();
            int i7 = currX - this.f699a;
            int i8 = currY - this.b;
            this.f699a = currX;
            this.b = currY;
            int[] iArr = recyclerView.f1565o0;
            iArr[0] = 0;
            iArr[1] = 0;
            boolean zR = recyclerView.r(i7, i8, 1, iArr, null);
            int[] iArr2 = recyclerView.f1565o0;
            if (zR) {
                i7 -= iArr2[0];
                i8 -= iArr2[1];
            }
            if (recyclerView.getOverScrollMode() != 2) {
                recyclerView.l(i7, i8);
            }
            if (recyclerView.f1556k != null) {
                iArr2[0] = 0;
                iArr2[1] = 0;
                recyclerView.X(i7, i8, iArr2);
                int i9 = iArr2[0];
                int i10 = iArr2[1];
                int i11 = i7 - i9;
                int i12 = i8 - i10;
                C0056x c0056x = recyclerView.f1558l.f662e;
                if (c0056x != null && !c0056x.f861d && c0056x.f862e) {
                    int iB = recyclerView.f1544c0.b();
                    if (iB == 0) {
                        c0056x.i();
                    } else if (c0056x.f859a >= iB) {
                        c0056x.f859a = iB - 1;
                        c0056x.g(i9, i10);
                    } else {
                        c0056x.g(i9, i10);
                    }
                }
                i5 = i9;
                i2 = i11;
                i3 = i12;
                i4 = i10;
            } else {
                i2 = i7;
                i3 = i8;
                i4 = 0;
                i5 = 0;
            }
            if (!recyclerView.f1560m.isEmpty()) {
                recyclerView.invalidate();
            }
            int[] iArr3 = recyclerView.f1565o0;
            iArr3[0] = 0;
            iArr3[1] = 0;
            int i13 = i4;
            recyclerView.s(i5, i4, i2, i3, null, 1, iArr3);
            int i14 = i2 - iArr2[0];
            int i15 = i3 - iArr2[1];
            if (i5 != 0 || i13 != 0) {
                recyclerView.t(i5, i13);
            }
            if (!recyclerView.awakenScrollBars()) {
                recyclerView.invalidate();
            }
            boolean z2 = overScroller.isFinished() || (((overScroller.getCurrX() == overScroller.getFinalX()) || i14 != 0) && ((overScroller.getCurrY() == overScroller.getFinalY()) || i15 != 0));
            C0056x c0056x2 = recyclerView.f1558l.f662e;
            if ((c0056x2 == null || !c0056x2.f861d) && z2) {
                if (recyclerView.getOverScrollMode() != 2) {
                    int currVelocity = (int) overScroller.getCurrVelocity();
                    if (i14 < 0) {
                        i6 = -currVelocity;
                    } else {
                        i6 = i14 > 0 ? currVelocity : 0;
                    }
                    if (i15 < 0) {
                        currVelocity = -currVelocity;
                    } else if (i15 <= 0) {
                        currVelocity = 0;
                    }
                    if (i6 < 0) {
                        recyclerView.v();
                        if (recyclerView.f1521D.isFinished()) {
                            recyclerView.f1521D.onAbsorb(-i6);
                        }
                    } else if (i6 > 0) {
                        recyclerView.w();
                        if (recyclerView.F.isFinished()) {
                            recyclerView.F.onAbsorb(i6);
                        }
                    }
                    if (currVelocity < 0) {
                        recyclerView.x();
                        if (recyclerView.f1522E.isFinished()) {
                            recyclerView.f1522E.onAbsorb(-currVelocity);
                        }
                    } else if (currVelocity > 0) {
                        recyclerView.u();
                        if (recyclerView.f1523G.isFinished()) {
                            recyclerView.f1523G.onAbsorb(currVelocity);
                        }
                    }
                    if (i6 != 0 || currVelocity != 0) {
                        WeakHashMap weakHashMap = K.J.f401a;
                        recyclerView.postInvalidateOnAnimation();
                    }
                }
                C0048o c0048o = recyclerView.f1542b0;
                int[] iArr4 = c0048o.f824c;
                if (iArr4 != null) {
                    Arrays.fill(iArr4, -1);
                }
                c0048o.f825d = 0;
            } else {
                a();
                RunnableC0050q runnableC0050q = recyclerView.f1541a0;
                if (runnableC0050q != null) {
                    runnableC0050q.a(recyclerView, i5, i13);
                }
            }
        }
        C0056x c0056x3 = recyclerView.f1558l.f662e;
        if (c0056x3 != null && c0056x3.f861d) {
            c0056x3.g(0, 0);
        }
        this.f702e = false;
        if (!this.f) {
            recyclerView.setScrollState(0);
            recyclerView.c0(1);
        } else {
            recyclerView.removeCallbacks(this);
            WeakHashMap weakHashMap2 = K.J.f401a;
            recyclerView.postOnAnimation(this);
        }
    }
}
