package N;

import I0.E;
import K.J;
import android.content.res.Resources;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewConfiguration;
import android.view.animation.AccelerateInterpolator;
import android.view.animation.AnimationUtils;
import android.widget.ListView;
import java.util.WeakHashMap;
import p013j.C0148s0;

/* JADX INFO: loaded from: classes.dex */
public final class d implements View.OnTouchListener {

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public static final int f515r = ViewConfiguration.getTapTimeout();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final a f516a;
    public final AccelerateInterpolator b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final ListView f517c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public E f518d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float[] f519e;
    public final float[] f;
    public final int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f520h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final float[] f521i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final float[] f522j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final float[] f523k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f524l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f525m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f526n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f527o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f528p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final C0148s0 f529q;

    public d(C0148s0 c0148s0) {
        a aVar = new a();
        aVar.f512e = Long.MIN_VALUE;
        aVar.g = -1L;
        aVar.f = 0L;
        this.f516a = aVar;
        this.b = new AccelerateInterpolator();
        float[] fArr = {0.0f, 0.0f};
        this.f519e = fArr;
        float[] fArr2 = {Float.MAX_VALUE, Float.MAX_VALUE};
        this.f = fArr2;
        float[] fArr3 = {0.0f, 0.0f};
        this.f521i = fArr3;
        float[] fArr4 = {0.0f, 0.0f};
        this.f522j = fArr4;
        float[] fArr5 = {Float.MAX_VALUE, Float.MAX_VALUE};
        this.f523k = fArr5;
        this.f517c = c0148s0;
        float f = Resources.getSystem().getDisplayMetrics().density;
        float f2 = ((int) ((1575.0f * f) + 0.5f)) / 1000.0f;
        fArr5[0] = f2;
        fArr5[1] = f2;
        float f3 = ((int) ((f * 315.0f) + 0.5f)) / 1000.0f;
        fArr4[0] = f3;
        fArr4[1] = f3;
        this.g = 1;
        fArr2[0] = Float.MAX_VALUE;
        fArr2[1] = Float.MAX_VALUE;
        fArr[0] = 0.2f;
        fArr[1] = 0.2f;
        fArr3[0] = 0.001f;
        fArr3[1] = 0.001f;
        this.f520h = f515r;
        aVar.f509a = 500;
        aVar.b = 500;
        this.f529q = c0148s0;
    }

    public static float b(float f, float f2, float f3) {
        if (f > f3) {
            return f3;
        }
        return f < f2 ? f2 : f;
    }

    /* JADX WARN: Code duplicated, block: B:12:0x003b A[RETURN] */
    /* JADX WARN: Code duplicated, block: B:13:0x003c  */
    /* JADX WARN: Code duplicated, block: B:15:0x004b  */
    /* JADX WARN: Code duplicated, block: B:17:0x0051  */
    public final float a(float f, float f2, float f3, int i2) {
        float fB;
        float interpolation;
        float fB2 = b(this.f519e[i2] * f2, 0.0f, this.f[i2]);
        float fC = c(f2 - f, fB2) - c(f, fB2);
        AccelerateInterpolator accelerateInterpolator = this.b;
        if (fC >= 0.0f) {
            if (fC > 0.0f) {
                interpolation = accelerateInterpolator.getInterpolation(fC);
            } else {
                fB = 0.0f;
            }
            if (fB == 0.0f) {
                return 0.0f;
            }
            float f4 = this.f521i[i2];
            float f5 = this.f522j[i2];
            float f6 = this.f523k[i2];
            float f7 = f4 * f3;
            return fB > 0.0f ? b(fB * f7, f5, f6) : -b((-fB) * f7, f5, f6);
        }
        interpolation = -accelerateInterpolator.getInterpolation(-fC);
        fB = b(interpolation, -1.0f, 1.0f);
        if (fB == 0.0f) {
            return 0.0f;
        }
        float f8 = this.f521i[i2];
        float f9 = this.f522j[i2];
        float f10 = this.f523k[i2];
        float f11 = f8 * f3;
        if (fB > 0.0f) {
        }
    }

    public final float c(float f, float f2) {
        if (f2 == 0.0f) {
            return 0.0f;
        }
        int i2 = this.g;
        if (i2 == 0 || i2 == 1) {
            if (f < f2) {
                if (f >= 0.0f) {
                    return 1.0f - (f / f2);
                }
                if (this.f527o && i2 == 1) {
                    return 1.0f;
                }
            }
        } else if (i2 == 2 && f < 0.0f) {
            return f / (-f2);
        }
        return 0.0f;
    }

    public final void d() {
        int i2 = 0;
        if (this.f525m) {
            this.f527o = false;
            return;
        }
        a aVar = this.f516a;
        long jCurrentAnimationTimeMillis = AnimationUtils.currentAnimationTimeMillis();
        int i3 = (int) (jCurrentAnimationTimeMillis - aVar.f512e);
        int i4 = aVar.b;
        if (i3 > i4) {
            i2 = i4;
        } else if (i3 >= 0) {
            i2 = i3;
        }
        aVar.f514i = i2;
        aVar.f513h = aVar.a(jCurrentAnimationTimeMillis);
        aVar.g = jCurrentAnimationTimeMillis;
    }

    public final boolean e() {
        C0148s0 c0148s0;
        int count;
        a aVar = this.f516a;
        float f = aVar.f511d;
        int iAbs = (int) (f / Math.abs(f));
        Math.abs(aVar.f510c);
        if (iAbs == 0 || (count = (c0148s0 = this.f529q).getCount()) == 0) {
            return false;
        }
        int childCount = c0148s0.getChildCount();
        int firstVisiblePosition = c0148s0.getFirstVisiblePosition();
        int i2 = firstVisiblePosition + childCount;
        if (iAbs > 0) {
            if (i2 >= count && c0148s0.getChildAt(childCount - 1).getBottom() <= c0148s0.getHeight()) {
                return false;
            }
        } else {
            if (iAbs >= 0) {
                return false;
            }
            if (firstVisiblePosition <= 0 && c0148s0.getChildAt(0).getTop() >= 0) {
                return false;
            }
        }
        return true;
    }

    /* JADX WARN: Code duplicated, block: B:13:0x0016  */
    @Override // android.view.View.OnTouchListener
    public final boolean onTouch(View view, MotionEvent motionEvent) {
        int i2;
        int i3 = 1;
        if (!this.f528p) {
            return false;
        }
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked != 0) {
            if (actionMasked == 1) {
                d();
            } else if (actionMasked != 2) {
                if (actionMasked == 3) {
                    d();
                }
            }
            return false;
        }
        this.f526n = true;
        this.f524l = false;
        float x2 = motionEvent.getX();
        float width = view.getWidth();
        ListView listView = this.f517c;
        float fA = a(x2, width, listView.getWidth(), 0);
        float fA2 = a(motionEvent.getY(), view.getHeight(), listView.getHeight(), 1);
        a aVar = this.f516a;
        aVar.f510c = fA;
        aVar.f511d = fA2;
        if (!this.f527o && e()) {
            if (this.f518d == null) {
                this.f518d = new E(i3, this);
            }
            this.f527o = true;
            this.f525m = true;
            if (this.f524l || (i2 = this.f520h) <= 0) {
                this.f518d.run();
            } else {
                E e2 = this.f518d;
                long j2 = i2;
                WeakHashMap weakHashMap = J.f401a;
                listView.postOnAnimationDelayed(e2, j2);
            }
            this.f524l = true;
        }
        return false;
    }
}
