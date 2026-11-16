package P;

import I0.E;
import K.J;
import android.content.Context;
import android.util.Log;
import android.view.MotionEvent;
import android.view.VelocityTracker;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.ViewParent;
import android.widget.OverScroller;
import androidx.coordinatorlayout.widget.CoordinatorLayout;
import java.util.Arrays;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class f {

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public static final d f559v = new d(0);

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public int f560a;
    public final int b;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public float[] f562d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public float[] f563e;
    public float[] f;
    public float[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int[] f564h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int[] f565i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int[] f566j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f567k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public VelocityTracker f568l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final float f569m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final float f570n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final int f571o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final OverScroller f572p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final e f573q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public View f574r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f575s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final CoordinatorLayout f576t;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f561c = -1;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final E f577u = new E(2, this);

    public f(Context context, CoordinatorLayout coordinatorLayout, e eVar) {
        if (coordinatorLayout == null) {
            throw new IllegalArgumentException("Parent view may not be null");
        }
        if (eVar == null) {
            throw new IllegalArgumentException("Callback may not be null");
        }
        this.f576t = coordinatorLayout;
        this.f573q = eVar;
        ViewConfiguration viewConfiguration = ViewConfiguration.get(context);
        this.f571o = (int) ((context.getResources().getDisplayMetrics().density * 20.0f) + 0.5f);
        this.b = viewConfiguration.getScaledTouchSlop();
        this.f569m = viewConfiguration.getScaledMaximumFlingVelocity();
        this.f570n = viewConfiguration.getScaledMinimumFlingVelocity();
        this.f572p = new OverScroller(context, f559v);
    }

    public final void a() {
        this.f561c = -1;
        float[] fArr = this.f562d;
        if (fArr != null) {
            Arrays.fill(fArr, 0.0f);
            Arrays.fill(this.f563e, 0.0f);
            Arrays.fill(this.f, 0.0f);
            Arrays.fill(this.g, 0.0f);
            Arrays.fill(this.f564h, 0);
            Arrays.fill(this.f565i, 0);
            Arrays.fill(this.f566j, 0);
            this.f567k = 0;
        }
        VelocityTracker velocityTracker = this.f568l;
        if (velocityTracker != null) {
            velocityTracker.recycle();
            this.f568l = null;
        }
    }

    public final void b(View view, int i2) {
        ViewParent parent = view.getParent();
        CoordinatorLayout coordinatorLayout = this.f576t;
        if (parent != coordinatorLayout) {
            throw new IllegalArgumentException("captureChildView: parameter must be a descendant of the ViewDragHelper's tracked parent view (" + coordinatorLayout + ")");
        }
        this.f574r = view;
        this.f561c = i2;
        this.f573q.J(view, i2);
        n(1);
    }

    public final boolean c(View view, float f, float f2) {
        if (view == null) {
            return false;
        }
        e eVar = this.f573q;
        boolean z2 = eVar.x(view) > 0;
        boolean z3 = eVar.y() > 0;
        if (z2 && z3) {
            float f3 = (f2 * f2) + (f * f);
            int i2 = this.b;
            return f3 > ((float) (i2 * i2));
        }
        if (z2) {
            return Math.abs(f) > ((float) this.b);
        }
        return z3 && Math.abs(f2) > ((float) this.b);
    }

    public final void d(int i2) {
        float[] fArr = this.f562d;
        if (fArr != null) {
            int i3 = this.f567k;
            int i4 = 1 << i2;
            if ((i3 & i4) != 0) {
                fArr[i2] = 0.0f;
                this.f563e[i2] = 0.0f;
                this.f[i2] = 0.0f;
                this.g[i2] = 0.0f;
                this.f564h[i2] = 0;
                this.f565i[i2] = 0;
                this.f566j[i2] = 0;
                this.f567k = (~i4) & i3;
            }
        }
    }

    public final int e(int i2, int i3, int i4) {
        if (i2 == 0) {
            return 0;
        }
        int width = this.f576t.getWidth();
        float f = width / 2;
        float fSin = (((float) Math.sin((Math.min(1.0f, Math.abs(i2) / width) - 0.5f) * 0.47123894f)) * f) + f;
        int iAbs = Math.abs(i3);
        return Math.min(iAbs > 0 ? Math.round(Math.abs(fSin / iAbs) * 1000.0f) * 4 : (int) (((Math.abs(i2) / i4) + 1.0f) * 256.0f), 600);
    }

    public final boolean f() {
        if (this.f560a == 2) {
            OverScroller overScroller = this.f572p;
            boolean zComputeScrollOffset = overScroller.computeScrollOffset();
            int currX = overScroller.getCurrX();
            int currY = overScroller.getCurrY();
            int left = currX - this.f574r.getLeft();
            int top = currY - this.f574r.getTop();
            if (left != 0) {
                View view = this.f574r;
                WeakHashMap weakHashMap = J.f401a;
                view.offsetLeftAndRight(left);
            }
            if (top != 0) {
                View view2 = this.f574r;
                WeakHashMap weakHashMap2 = J.f401a;
                view2.offsetTopAndBottom(top);
            }
            if (left != 0 || top != 0) {
                this.f573q.L(this.f574r, currX, currY);
            }
            if (zComputeScrollOffset && currX == overScroller.getFinalX() && currY == overScroller.getFinalY()) {
                overScroller.abortAnimation();
                zComputeScrollOffset = false;
            }
            if (!zComputeScrollOffset) {
                this.f576t.post(this.f577u);
            }
        }
        return this.f560a == 2;
    }

    public final View g(int i2, int i3) {
        CoordinatorLayout coordinatorLayout = this.f576t;
        for (int childCount = coordinatorLayout.getChildCount() - 1; childCount >= 0; childCount--) {
            this.f573q.getClass();
            View childAt = coordinatorLayout.getChildAt(childCount);
            if (i2 >= childAt.getLeft() && i2 < childAt.getRight() && i3 >= childAt.getTop() && i3 < childAt.getBottom()) {
                return childAt;
            }
        }
        return null;
    }

    public final boolean h(int i2, int i3, int i4, int i5) {
        float f;
        float f2;
        float f3;
        float f4;
        int left = this.f574r.getLeft();
        int top = this.f574r.getTop();
        int i6 = i2 - left;
        int i7 = i3 - top;
        OverScroller overScroller = this.f572p;
        int i8 = 0;
        if (i6 == 0 && i7 == 0) {
            overScroller.abortAnimation();
            n(0);
            return false;
        }
        View view = this.f574r;
        int i9 = (int) this.f570n;
        int i10 = (int) this.f569m;
        int iAbs = Math.abs(i4);
        if (iAbs < i9) {
            i4 = 0;
        } else if (iAbs > i10) {
            i4 = i4 > 0 ? i10 : -i10;
        }
        int iAbs2 = Math.abs(i5);
        if (iAbs2 < i9) {
            i5 = i8;
        } else if (iAbs2 > i10) {
            if (i5 > 0) {
                i5 = i10;
            } else {
                i8 = -i10;
                i5 = i8;
            }
        }
        int iAbs3 = Math.abs(i6);
        int iAbs4 = Math.abs(i7);
        int iAbs5 = Math.abs(i4);
        int iAbs6 = Math.abs(i5);
        int i11 = iAbs5 + iAbs6;
        int i12 = iAbs3 + iAbs4;
        if (i4 != 0) {
            f = iAbs5;
            f2 = i11;
        } else {
            f = iAbs3;
            f2 = i12;
        }
        float f5 = f / f2;
        if (i5 != 0) {
            f3 = iAbs6;
            f4 = i11;
        } else {
            f3 = iAbs4;
            f4 = i12;
        }
        float f6 = f3 / f4;
        e eVar = this.f573q;
        overScroller.startScroll(left, top, i6, i7, (int) ((e(i7, i5, eVar.y()) * f6) + (e(i6, i4, eVar.x(view)) * f5)));
        n(2);
        return true;
    }

    public final boolean i(int i2) {
        if ((this.f567k & (1 << i2)) != 0) {
            return true;
        }
        Log.e("ViewDragHelper", "Ignoring pointerId=" + i2 + " because ACTION_DOWN was not received for this pointer before ACTION_MOVE. It likely happened because  ViewDragHelper did not receive all the events in the event stream.");
        return false;
    }

    public final void j(MotionEvent motionEvent) {
        int i2;
        int actionMasked = motionEvent.getActionMasked();
        int actionIndex = motionEvent.getActionIndex();
        if (actionMasked == 0) {
            a();
        }
        if (this.f568l == null) {
            this.f568l = VelocityTracker.obtain();
        }
        this.f568l.addMovement(motionEvent);
        int i3 = 0;
        if (actionMasked == 0) {
            float x2 = motionEvent.getX();
            float y2 = motionEvent.getY();
            int pointerId = motionEvent.getPointerId(0);
            View viewG = g((int) x2, (int) y2);
            l(x2, y2, pointerId);
            q(viewG, pointerId);
            int i4 = this.f564h[pointerId];
            return;
        }
        if (actionMasked == 1) {
            if (this.f560a == 1) {
                k();
            }
            a();
            return;
        }
        e eVar = this.f573q;
        if (actionMasked != 2) {
            if (actionMasked == 3) {
                if (this.f560a == 1) {
                    this.f575s = true;
                    eVar.M(this.f574r, 0.0f, 0.0f);
                    this.f575s = false;
                    if (this.f560a == 1) {
                        n(0);
                    }
                }
                a();
                return;
            }
            if (actionMasked == 5) {
                int pointerId2 = motionEvent.getPointerId(actionIndex);
                float x3 = motionEvent.getX(actionIndex);
                float y3 = motionEvent.getY(actionIndex);
                l(x3, y3, pointerId2);
                if (this.f560a == 0) {
                    q(g((int) x3, (int) y3), pointerId2);
                    int i5 = this.f564h[pointerId2];
                    return;
                }
                int i6 = (int) x3;
                int i7 = (int) y3;
                View view = this.f574r;
                if (view != null) {
                    i3 = (i6 < view.getLeft() || i6 >= view.getRight() || i7 < view.getTop() || i7 >= view.getBottom()) ? 0 : 1;
                }
                if (i3 != 0) {
                    q(this.f574r, pointerId2);
                    return;
                }
                return;
            }
            if (actionMasked != 6) {
                return;
            }
            int pointerId3 = motionEvent.getPointerId(actionIndex);
            if (this.f560a == 1 && pointerId3 == this.f561c) {
                int pointerCount = motionEvent.getPointerCount();
                while (true) {
                    if (i3 >= pointerCount) {
                        i2 = -1;
                        break;
                    }
                    int pointerId4 = motionEvent.getPointerId(i3);
                    if (pointerId4 != this.f561c) {
                        View viewG2 = g((int) motionEvent.getX(i3), (int) motionEvent.getY(i3));
                        View view2 = this.f574r;
                        if (viewG2 == view2 && q(view2, pointerId4)) {
                            i2 = this.f561c;
                            break;
                        }
                    }
                    i3++;
                }
                if (i2 == -1) {
                    k();
                }
            }
            d(pointerId3);
            return;
        }
        if (this.f560a == 1) {
            if (i(this.f561c)) {
                int iFindPointerIndex = motionEvent.findPointerIndex(this.f561c);
                float x4 = motionEvent.getX(iFindPointerIndex);
                float y4 = motionEvent.getY(iFindPointerIndex);
                float[] fArr = this.f;
                int i8 = this.f561c;
                int i9 = (int) (x4 - fArr[i8]);
                int i10 = (int) (y4 - this.g[i8]);
                int left = this.f574r.getLeft() + i9;
                int top = this.f574r.getTop() + i10;
                int left2 = this.f574r.getLeft();
                int top2 = this.f574r.getTop();
                if (i9 != 0) {
                    left = eVar.g(this.f574r, left);
                    WeakHashMap weakHashMap = J.f401a;
                    this.f574r.offsetLeftAndRight(left - left2);
                }
                if (i10 != 0) {
                    top = eVar.h(this.f574r, top);
                    WeakHashMap weakHashMap2 = J.f401a;
                    this.f574r.offsetTopAndBottom(top - top2);
                }
                if (i9 != 0 || i10 != 0) {
                    eVar.L(this.f574r, left, top);
                }
                m(motionEvent);
                return;
            }
            return;
        }
        int pointerCount2 = motionEvent.getPointerCount();
        while (i3 < pointerCount2) {
            int pointerId5 = motionEvent.getPointerId(i3);
            if (i(pointerId5)) {
                float x5 = motionEvent.getX(i3);
                float y5 = motionEvent.getY(i3);
                float f = x5 - this.f562d[pointerId5];
                float f2 = y5 - this.f563e[pointerId5];
                Math.abs(f);
                Math.abs(f2);
                int i11 = this.f564h[pointerId5];
                Math.abs(f2);
                Math.abs(f);
                int i12 = this.f564h[pointerId5];
                Math.abs(f);
                Math.abs(f2);
                int i13 = this.f564h[pointerId5];
                Math.abs(f2);
                Math.abs(f);
                int i14 = this.f564h[pointerId5];
                if (this.f560a != 1) {
                    View viewG3 = g((int) x5, (int) y5);
                    if (c(viewG3, f, f2) && q(viewG3, pointerId5)) {
                        break;
                    }
                } else {
                    break;
                }
            }
            i3++;
        }
        m(motionEvent);
    }

    public final void k() {
        VelocityTracker velocityTracker = this.f568l;
        float f = this.f569m;
        velocityTracker.computeCurrentVelocity(1000, f);
        float xVelocity = this.f568l.getXVelocity(this.f561c);
        float f2 = this.f570n;
        float fAbs = Math.abs(xVelocity);
        float f3 = 0.0f;
        if (fAbs < f2) {
            xVelocity = 0.0f;
        } else if (fAbs > f) {
            xVelocity = xVelocity > 0.0f ? f : -f;
        }
        float yVelocity = this.f568l.getYVelocity(this.f561c);
        float fAbs2 = Math.abs(yVelocity);
        if (fAbs2 >= f2) {
            if (fAbs2 > f) {
                if (yVelocity <= 0.0f) {
                    f = -f;
                }
                f3 = f;
            } else {
                f3 = yVelocity;
            }
        }
        this.f575s = true;
        this.f573q.M(this.f574r, xVelocity, f3);
        this.f575s = false;
        if (this.f560a == 1) {
            n(0);
        }
    }

    public final void l(float f, float f2, int i2) {
        float[] fArr = this.f562d;
        if (fArr == null || fArr.length <= i2) {
            int i3 = i2 + 1;
            float[] fArr2 = new float[i3];
            float[] fArr3 = new float[i3];
            float[] fArr4 = new float[i3];
            float[] fArr5 = new float[i3];
            int[] iArr = new int[i3];
            int[] iArr2 = new int[i3];
            int[] iArr3 = new int[i3];
            if (fArr != null) {
                System.arraycopy(fArr, 0, fArr2, 0, fArr.length);
                float[] fArr6 = this.f563e;
                System.arraycopy(fArr6, 0, fArr3, 0, fArr6.length);
                float[] fArr7 = this.f;
                System.arraycopy(fArr7, 0, fArr4, 0, fArr7.length);
                float[] fArr8 = this.g;
                System.arraycopy(fArr8, 0, fArr5, 0, fArr8.length);
                int[] iArr4 = this.f564h;
                System.arraycopy(iArr4, 0, iArr, 0, iArr4.length);
                int[] iArr5 = this.f565i;
                System.arraycopy(iArr5, 0, iArr2, 0, iArr5.length);
                int[] iArr6 = this.f566j;
                System.arraycopy(iArr6, 0, iArr3, 0, iArr6.length);
            }
            this.f562d = fArr2;
            this.f563e = fArr3;
            this.f = fArr4;
            this.g = fArr5;
            this.f564h = iArr;
            this.f565i = iArr2;
            this.f566j = iArr3;
        }
        float[] fArr9 = this.f562d;
        this.f[i2] = f;
        fArr9[i2] = f;
        float[] fArr10 = this.f563e;
        this.g[i2] = f2;
        fArr10[i2] = f2;
        int[] iArr7 = this.f564h;
        int i4 = (int) f;
        int i5 = (int) f2;
        CoordinatorLayout coordinatorLayout = this.f576t;
        int left = coordinatorLayout.getLeft();
        int i6 = this.f571o;
        int i7 = i4 < left + i6 ? 1 : 0;
        if (i5 < coordinatorLayout.getTop() + i6) {
            i7 |= 4;
        }
        if (i4 > coordinatorLayout.getRight() - i6) {
            i7 |= 2;
        }
        if (i5 > coordinatorLayout.getBottom() - i6) {
            i7 |= 8;
        }
        iArr7[i2] = i7;
        this.f567k |= 1 << i2;
    }

    public final void m(MotionEvent motionEvent) {
        int pointerCount = motionEvent.getPointerCount();
        for (int i2 = 0; i2 < pointerCount; i2++) {
            int pointerId = motionEvent.getPointerId(i2);
            if (i(pointerId)) {
                float x2 = motionEvent.getX(i2);
                float y2 = motionEvent.getY(i2);
                this.f[pointerId] = x2;
                this.g[pointerId] = y2;
            }
        }
    }

    public final void n(int i2) {
        this.f576t.removeCallbacks(this.f577u);
        if (this.f560a != i2) {
            this.f560a = i2;
            this.f573q.K(i2);
            if (this.f560a == 0) {
                this.f574r = null;
            }
        }
    }

    public final boolean o(int i2, int i3) {
        if (this.f575s) {
            return h(i2, i3, (int) this.f568l.getXVelocity(this.f561c), (int) this.f568l.getYVelocity(this.f561c));
        }
        throw new IllegalStateException("Cannot settleCapturedViewAt outside of a call to Callback#onViewReleased");
    }

    /* JADX WARN: Code duplicated, block: B:52:0x00d6  */
    /* JADX WARN: Code duplicated, block: B:61:0x0114  */
    public final boolean p(MotionEvent motionEvent) {
        View viewG;
        int actionMasked = motionEvent.getActionMasked();
        int actionIndex = motionEvent.getActionIndex();
        if (actionMasked == 0) {
            a();
        }
        if (this.f568l == null) {
            this.f568l = VelocityTracker.obtain();
        }
        this.f568l.addMovement(motionEvent);
        if (actionMasked == 0) {
            float x2 = motionEvent.getX();
            float y2 = motionEvent.getY();
            int pointerId = motionEvent.getPointerId(0);
            l(x2, y2, pointerId);
            View viewG2 = g((int) x2, (int) y2);
            if (viewG2 == this.f574r && this.f560a == 2) {
                q(viewG2, pointerId);
            }
            int i2 = this.f564h[pointerId];
        } else if (actionMasked == 1) {
            a();
        } else if (actionMasked != 2) {
            if (actionMasked == 3) {
                a();
            } else if (actionMasked == 5) {
                int pointerId2 = motionEvent.getPointerId(actionIndex);
                float x3 = motionEvent.getX(actionIndex);
                float y3 = motionEvent.getY(actionIndex);
                l(x3, y3, pointerId2);
                int i3 = this.f560a;
                if (i3 == 0) {
                    int i4 = this.f564h[pointerId2];
                } else if (i3 == 2 && (viewG = g((int) x3, (int) y3)) == this.f574r) {
                    q(viewG, pointerId2);
                }
            } else if (actionMasked == 6) {
                d(motionEvent.getPointerId(actionIndex));
            }
        } else if (this.f562d != null && this.f563e != null) {
            int pointerCount = motionEvent.getPointerCount();
            for (int i5 = 0; i5 < pointerCount; i5++) {
                int pointerId3 = motionEvent.getPointerId(i5);
                if (i(pointerId3)) {
                    float x4 = motionEvent.getX(i5);
                    float y4 = motionEvent.getY(i5);
                    float f = x4 - this.f562d[pointerId3];
                    float f2 = y4 - this.f563e[pointerId3];
                    View viewG3 = g((int) x4, (int) y4);
                    boolean z2 = viewG3 != null && c(viewG3, f, f2);
                    if (!z2) {
                        Math.abs(f);
                        Math.abs(f2);
                        int i6 = this.f564h[pointerId3];
                        Math.abs(f2);
                        Math.abs(f);
                        int i7 = this.f564h[pointerId3];
                        Math.abs(f);
                        Math.abs(f2);
                        int i8 = this.f564h[pointerId3];
                        Math.abs(f2);
                        Math.abs(f);
                        int i9 = this.f564h[pointerId3];
                        if (this.f560a != 1) {
                            break;
                        }
                    } else {
                        int left = viewG3.getLeft();
                        e eVar = this.f573q;
                        int iG = eVar.g(viewG3, ((int) f) + left);
                        int top = viewG3.getTop();
                        int iH = eVar.h(viewG3, ((int) f2) + top);
                        int iX = eVar.x(viewG3);
                        int iY = eVar.y();
                        if ((iX == 0 || (iX > 0 && iG == left)) && (iY == 0 || (iY > 0 && iH == top))) {
                            break;
                        }
                        Math.abs(f);
                        Math.abs(f2);
                        int i10 = this.f564h[pointerId3];
                        Math.abs(f2);
                        Math.abs(f);
                        int i11 = this.f564h[pointerId3];
                        Math.abs(f);
                        Math.abs(f2);
                        int i12 = this.f564h[pointerId3];
                        Math.abs(f2);
                        Math.abs(f);
                        int i13 = this.f564h[pointerId3];
                        if (this.f560a != 1 || (z2 && q(viewG3, pointerId3))) {
                            break;
                        }
                    }
                }
            }
            m(motionEvent);
        }
        return this.f560a == 1;
    }

    public final boolean q(View view, int i2) {
        if (view == this.f574r && this.f561c == i2) {
            return true;
        }
        if (view == null || !this.f573q.Y(view, i2)) {
            return false;
        }
        this.f561c = i2;
        b(view, i2);
        return true;
    }
}
