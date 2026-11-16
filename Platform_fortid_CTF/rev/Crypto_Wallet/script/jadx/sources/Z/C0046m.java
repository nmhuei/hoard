package Z;

import android.R;
import android.animation.ValueAnimator;
import android.graphics.Canvas;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.StateListDrawable;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.WeakHashMap;

/* JADX INFO: renamed from: Z.m, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0046m extends I {

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public static final int[] f795C = {R.attr.state_pressed};

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public static final int[] f796D = new int[0];

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public int f797A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public final I0.E f798B;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f799a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final StateListDrawable f800c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final Drawable f801d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f802e;
    public final int f;
    public final StateListDrawable g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Drawable f803h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final int f804i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f805j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f806k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f807l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public float f808m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public int f809n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f810o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public float f811p;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final RecyclerView f814s;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final ValueAnimator f821z;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f812q = 0;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f813r = 0;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f815t = false;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public boolean f816u = false;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f817v = 0;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public int f818w = 0;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final int[] f819x = new int[2];

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public final int[] f820y = new int[2];

    /* JADX WARN: Type inference fix 'apply assigned field type' failed
    java.lang.UnsupportedOperationException: ArgType.getObject(), call class: class jadx.core.dex.instructions.args.ArgType$UnknownArg
    	at jadx.core.dex.instructions.args.ArgType.getObject(ArgType.java:596)
    	at jadx.core.dex.attributes.nodes.ClassTypeVarsAttr.getTypeVarsMapFor(ClassTypeVarsAttr.java:35)
    	at jadx.core.dex.nodes.utils.TypeUtils.replaceClassGenerics(TypeUtils.java:177)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.insertExplicitUseCast(FixTypesVisitor.java:397)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.tryFieldTypeWithNewCasts(FixTypesVisitor.java:359)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.applyFieldType(FixTypesVisitor.java:309)
    	at jadx.core.dex.visitors.typeinference.FixTypesVisitor.visit(FixTypesVisitor.java:94)
     */
    public C0046m(RecyclerView recyclerView, StateListDrawable stateListDrawable, Drawable drawable, StateListDrawable stateListDrawable2, Drawable drawable2, int i2, int i3, int i4) {
        ValueAnimator valueAnimatorOfFloat = ValueAnimator.ofFloat(0.0f, 1.0f);
        this.f821z = valueAnimatorOfFloat;
        this.f797A = 0;
        I0.E e2 = new I0.E(3, this);
        this.f798B = e2;
        C0044k c0044k = new C0044k(this);
        this.f800c = stateListDrawable;
        this.f801d = drawable;
        this.g = stateListDrawable2;
        this.f803h = drawable2;
        this.f802e = Math.max(i2, stateListDrawable.getIntrinsicWidth());
        this.f = Math.max(i2, drawable.getIntrinsicWidth());
        this.f804i = Math.max(i2, stateListDrawable2.getIntrinsicWidth());
        this.f805j = Math.max(i2, drawable2.getIntrinsicWidth());
        this.f799a = i3;
        this.b = i4;
        stateListDrawable.setAlpha(255);
        drawable.setAlpha(255);
        valueAnimatorOfFloat.addListener(new C0045l(this));
        valueAnimatorOfFloat.addUpdateListener(new I0.F(1 == true ? 1 : 0, this));
        RecyclerView recyclerView2 = this.f814s;
        if (recyclerView2 == recyclerView) {
            return;
        }
        if (recyclerView2 != null) {
            L l2 = recyclerView2.f1558l;
            if (l2 != null) {
                l2.c("Cannot remove item decoration during a scroll  or layout");
            }
            ArrayList arrayList = recyclerView2.f1560m;
            arrayList.remove(this);
            if (arrayList.isEmpty()) {
                recyclerView2.setWillNotDraw(recyclerView2.getOverScrollMode() == 2);
            }
            recyclerView2.N();
            recyclerView2.requestLayout();
            RecyclerView recyclerView3 = this.f814s;
            recyclerView3.f1562n.remove(this);
            if (recyclerView3.f1564o == this) {
                recyclerView3.f1564o = null;
            }
            ArrayList arrayList2 = this.f814s.f1548e0;
            if (arrayList2 != null) {
                arrayList2.remove(c0044k);
            }
            this.f814s.removeCallbacks(e2);
        }
        this.f814s = recyclerView;
        if (recyclerView != null) {
            recyclerView.g(this);
            this.f814s.f1562n.add(this);
            this.f814s.h(c0044k);
        }
    }

    public static int e(float f, float f2, int[] iArr, int i2, int i3, int i4) {
        int i5 = iArr[1] - iArr[0];
        if (i5 == 0) {
            return 0;
        }
        int i6 = i2 - i4;
        int i7 = (int) (((f2 - f) / i5) * i6);
        int i8 = i3 + i7;
        if (i8 >= i6 || i8 < 0) {
            return 0;
        }
        return i7;
    }

    @Override // Z.I
    public final void b(Canvas canvas, RecyclerView recyclerView) {
        int i2 = this.f812q;
        RecyclerView recyclerView2 = this.f814s;
        if (i2 != recyclerView2.getWidth() || this.f813r != recyclerView2.getHeight()) {
            this.f812q = recyclerView2.getWidth();
            this.f813r = recyclerView2.getHeight();
            f(0);
            return;
        }
        if (this.f797A != 0) {
            if (this.f815t) {
                int i3 = this.f812q;
                int i4 = this.f802e;
                int i5 = i3 - i4;
                int i6 = this.f807l;
                int i7 = this.f806k;
                int i8 = i6 - (i7 / 2);
                StateListDrawable stateListDrawable = this.f800c;
                stateListDrawable.setBounds(0, 0, i4, i7);
                int i9 = this.f813r;
                int i10 = this.f;
                Drawable drawable = this.f801d;
                drawable.setBounds(0, 0, i10, i9);
                WeakHashMap weakHashMap = K.J.f401a;
                if (recyclerView2.getLayoutDirection() == 1) {
                    drawable.draw(canvas);
                    canvas.translate(i4, i8);
                    canvas.scale(-1.0f, 1.0f);
                    stateListDrawable.draw(canvas);
                    canvas.scale(1.0f, 1.0f);
                    canvas.translate(-i4, -i8);
                } else {
                    canvas.translate(i5, 0.0f);
                    drawable.draw(canvas);
                    canvas.translate(0.0f, i8);
                    stateListDrawable.draw(canvas);
                    canvas.translate(-i5, -i8);
                }
            }
            if (this.f816u) {
                int i11 = this.f813r;
                int i12 = this.f804i;
                int i13 = i11 - i12;
                int i14 = this.f810o;
                int i15 = this.f809n;
                int i16 = i14 - (i15 / 2);
                StateListDrawable stateListDrawable2 = this.g;
                stateListDrawable2.setBounds(0, 0, i15, i12);
                int i17 = this.f812q;
                int i18 = this.f805j;
                Drawable drawable2 = this.f803h;
                drawable2.setBounds(0, 0, i17, i18);
                canvas.translate(0.0f, i13);
                drawable2.draw(canvas);
                canvas.translate(i16, 0.0f);
                stateListDrawable2.draw(canvas);
                canvas.translate(-i16, -i13);
            }
        }
    }

    public final boolean c(float f, float f2) {
        if (f2 >= this.f813r - this.f804i) {
            int i2 = this.f810o;
            int i3 = this.f809n;
            if (f >= i2 - (i3 / 2) && f <= (i3 / 2) + i2) {
                return true;
            }
        }
        return false;
    }

    public final boolean d(float f, float f2) {
        RecyclerView recyclerView = this.f814s;
        WeakHashMap weakHashMap = K.J.f401a;
        boolean z2 = recyclerView.getLayoutDirection() == 1;
        int i2 = this.f802e;
        if (z2) {
            if (f > i2 / 2) {
                return false;
            }
        } else if (f < this.f812q - i2) {
            return false;
        }
        int i3 = this.f807l;
        int i4 = this.f806k / 2;
        return f2 >= ((float) (i3 - i4)) && f2 <= ((float) (i4 + i3));
    }

    public final void f(int i2) {
        I0.E e2 = this.f798B;
        StateListDrawable stateListDrawable = this.f800c;
        if (i2 == 2 && this.f817v != 2) {
            stateListDrawable.setState(f795C);
            this.f814s.removeCallbacks(e2);
        }
        if (i2 == 0) {
            this.f814s.invalidate();
        } else {
            g();
        }
        if (this.f817v == 2 && i2 != 2) {
            stateListDrawable.setState(f796D);
            this.f814s.removeCallbacks(e2);
            this.f814s.postDelayed(e2, 1200);
        } else if (i2 == 1) {
            this.f814s.removeCallbacks(e2);
            this.f814s.postDelayed(e2, 1500);
        }
        this.f817v = i2;
    }

    public final void g() {
        int i2 = this.f797A;
        ValueAnimator valueAnimator = this.f821z;
        if (i2 != 0) {
            if (i2 != 3) {
                return;
            } else {
                valueAnimator.cancel();
            }
        }
        this.f797A = 1;
        valueAnimator.setFloatValues(((Float) valueAnimator.getAnimatedValue()).floatValue(), 1.0f);
        valueAnimator.setDuration(500L);
        valueAnimator.setStartDelay(0L);
        valueAnimator.start();
    }
}
