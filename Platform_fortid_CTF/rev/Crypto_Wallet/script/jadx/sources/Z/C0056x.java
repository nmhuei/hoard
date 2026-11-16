package Z;

import android.content.Context;
import android.graphics.PointF;
import android.util.DisplayMetrics;
import android.util.Log;
import android.view.View;
import android.view.ViewGroup;
import android.view.animation.DecelerateInterpolator;
import android.view.animation.LinearInterpolator;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: renamed from: Z.x, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public class C0056x {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f859a = -1;
    public RecyclerView b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public L f860c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f861d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f862e;
    public View f;
    public final V g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f863h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final LinearInterpolator f864i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final DecelerateInterpolator f865j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public PointF f866k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final DisplayMetrics f867l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f868m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public float f869n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f870o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f871p;

    public C0056x(Context context) {
        V v2 = new V();
        v2.f686d = -1;
        v2.f = false;
        v2.g = 0;
        v2.f684a = 0;
        v2.b = 0;
        v2.f685c = Integer.MIN_VALUE;
        v2.f687e = null;
        this.g = v2;
        this.f864i = new LinearInterpolator();
        this.f865j = new DecelerateInterpolator();
        this.f868m = false;
        this.f870o = 0;
        this.f871p = 0;
        this.f867l = context.getResources().getDisplayMetrics();
    }

    public static int a(int i2, int i3, int i4, int i5, int i6) {
        if (i6 == -1) {
            return i4 - i2;
        }
        if (i6 != 0) {
            if (i6 == 1) {
                return i5 - i3;
            }
            throw new IllegalArgumentException("snap preference should be one of the constants defined in SmoothScroller, starting with SNAP_");
        }
        int i7 = i4 - i2;
        if (i7 > 0) {
            return i7;
        }
        int i8 = i5 - i3;
        if (i8 < 0) {
            return i8;
        }
        return 0;
    }

    public int b(View view, int i2) {
        L l2 = this.f860c;
        if (l2 == null || !l2.d()) {
            return 0;
        }
        M m2 = (M) view.getLayoutParams();
        return a((view.getLeft() - ((M) view.getLayoutParams()).b.left) - ((ViewGroup.MarginLayoutParams) m2).leftMargin, view.getRight() + ((M) view.getLayoutParams()).b.right + ((ViewGroup.MarginLayoutParams) m2).rightMargin, l2.E(), l2.f669n - l2.F(), i2);
    }

    public int c(View view, int i2) {
        L l2 = this.f860c;
        if (l2 == null || !l2.e()) {
            return 0;
        }
        M m2 = (M) view.getLayoutParams();
        return a((view.getTop() - ((M) view.getLayoutParams()).b.top) - ((ViewGroup.MarginLayoutParams) m2).topMargin, view.getBottom() + ((M) view.getLayoutParams()).b.bottom + ((ViewGroup.MarginLayoutParams) m2).bottomMargin, l2.G(), l2.f670o - l2.D(), i2);
    }

    public float d(DisplayMetrics displayMetrics) {
        return 25.0f / displayMetrics.densityDpi;
    }

    public int e(int i2) {
        float fAbs = Math.abs(i2);
        if (!this.f868m) {
            this.f869n = d(this.f867l);
            this.f868m = true;
        }
        return (int) Math.ceil(fAbs * this.f869n);
    }

    public PointF f(int i2) {
        Object obj = this.f860c;
        if (obj instanceof W) {
            return ((W) obj).a(i2);
        }
        Log.w("RecyclerView", "You should override computeScrollVectorForPosition when the LayoutManager does not implement " + W.class.getCanonicalName());
        return null;
    }

    /* JADX WARN: Code duplicated, block: B:50:0x00f8  */
    public final void g(int i2, int i3) {
        PointF pointFF;
        RecyclerView recyclerView = this.b;
        if (this.f859a == -1 || recyclerView == null) {
            i();
        }
        if (this.f861d && this.f == null && this.f860c != null && (pointFF = f(this.f859a)) != null) {
            float f = pointFF.x;
            if (f != 0.0f || pointFF.y != 0.0f) {
                recyclerView.X((int) Math.signum(f), (int) Math.signum(pointFF.y), null);
            }
        }
        this.f861d = false;
        View view = this.f;
        V v2 = this.g;
        if (view != null) {
            this.b.getClass();
            a0 a0VarI = RecyclerView.I(view);
            if ((a0VarI != null ? a0VarI.b() : -1) == this.f859a) {
                View view2 = this.f;
                X x2 = recyclerView.f1544c0;
                h(view2, v2);
                v2.a(recyclerView);
                i();
            } else {
                Log.e("RecyclerView", "Passed over target position while smooth scrolling.");
                this.f = null;
            }
        }
        if (this.f862e) {
            X x3 = recyclerView.f1544c0;
            if (this.b.f1558l.v() == 0) {
                i();
            } else {
                int i4 = this.f870o;
                int i5 = i4 - i2;
                if (i4 * i5 <= 0) {
                    i5 = 0;
                }
                this.f870o = i5;
                int i6 = this.f871p;
                int i7 = i6 - i3;
                if (i6 * i7 <= 0) {
                    i7 = 0;
                }
                this.f871p = i7;
                if (i5 == 0 && i7 == 0) {
                    PointF pointFF2 = f(this.f859a);
                    if (pointFF2 != null) {
                        float f2 = pointFF2.x;
                        if (f2 == 0.0f && pointFF2.y == 0.0f) {
                            v2.f686d = this.f859a;
                            i();
                        } else {
                            float f3 = pointFF2.y;
                            float fSqrt = (float) Math.sqrt((f3 * f3) + (f2 * f2));
                            float f4 = pointFF2.x / fSqrt;
                            pointFF2.x = f4;
                            float f5 = pointFF2.y / fSqrt;
                            pointFF2.y = f5;
                            this.f866k = pointFF2;
                            this.f870o = (int) (f4 * 10000.0f);
                            this.f871p = (int) (f5 * 10000.0f);
                            int iE = e(10000);
                            int i8 = (int) (this.f870o * 1.2f);
                            int i9 = (int) (this.f871p * 1.2f);
                            LinearInterpolator linearInterpolator = this.f864i;
                            v2.f684a = i8;
                            v2.b = i9;
                            v2.f685c = (int) (iE * 1.2f);
                            v2.f687e = linearInterpolator;
                            v2.f = true;
                        }
                    } else {
                        v2.f686d = this.f859a;
                        i();
                    }
                }
            }
            boolean z2 = v2.f686d >= 0;
            v2.a(recyclerView);
            if (z2 && this.f862e) {
                this.f861d = true;
                recyclerView.f1539W.a();
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:10:0x0015  */
    public void h(View view, V v2) {
        int i2;
        PointF pointF = this.f866k;
        int i3 = 0;
        if (pointF != null) {
            float f = pointF.x;
            if (f == 0.0f) {
                i2 = 0;
            } else {
                i2 = f > 0.0f ? 1 : -1;
            }
        } else {
            i2 = 0;
        }
        int iB = b(view, i2);
        PointF pointF2 = this.f866k;
        if (pointF2 != null) {
            float f2 = pointF2.y;
            if (f2 != 0.0f) {
                i3 = f2 > 0.0f ? 1 : -1;
            }
        }
        int iC = c(view, i3);
        int iCeil = (int) Math.ceil(((double) e((int) Math.sqrt((iC * iC) + (iB * iB)))) / 0.3356d);
        if (iCeil > 0) {
            DecelerateInterpolator decelerateInterpolator = this.f865j;
            v2.f684a = -iB;
            v2.b = -iC;
            v2.f685c = iCeil;
            v2.f687e = decelerateInterpolator;
            v2.f = true;
        }
    }

    public final void i() {
        if (this.f862e) {
            this.f862e = false;
            this.f871p = 0;
            this.f870o = 0;
            this.f866k = null;
            this.b.f1544c0.f688a = -1;
            this.f = null;
            this.f859a = -1;
            this.f861d = false;
            L l2 = this.f860c;
            if (l2.f662e == this) {
                l2.f662e = null;
            }
            this.f860c = null;
            this.b = null;
        }
    }
}
