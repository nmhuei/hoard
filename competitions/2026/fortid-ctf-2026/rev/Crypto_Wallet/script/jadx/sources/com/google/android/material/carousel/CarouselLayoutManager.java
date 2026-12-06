package com.google.android.material.carousel;

import G0.f;
import X.d;
import Z.A;
import Z.L;
import Z.M;
import Z.S;
import Z.W;
import Z.X;
import android.annotation.SuppressLint;
import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.PointF;
import android.graphics.Rect;
import android.util.AttributeSet;
import android.util.Log;
import android.view.View;
import android.view.accessibility.AccessibilityEvent;
import androidx.recyclerview.widget.RecyclerView;
import com.fortid.cryptowallet.R;
import com.google.android.material.carousel.CarouselLayoutManager;
import p016k0.a;
import p031s0.b;
import p031s0.c;
import p031s0.e;

/* JADX INFO: loaded from: classes.dex */
public class CarouselLayoutManager extends L implements W {

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final e f1734p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public c f1735q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final View.OnLayoutChangeListener f1736r;

    public CarouselLayoutManager() {
        e eVar = new e();
        new b();
        this.f1736r = new View.OnLayoutChangeListener() { // from class: s0.a
            @Override // android.view.View.OnLayoutChangeListener
            public final void onLayoutChange(View view, int i2, int i3, int i4, int i5, int i6, int i7, int i8, int i9) {
                CarouselLayoutManager carouselLayoutManager = this.f3033a;
                carouselLayoutManager.getClass();
                if (i2 == i6 && i3 == i7 && i4 == i8 && i5 == i9) {
                    return;
                }
                view.post(new f(11, carouselLayoutManager));
            }
        };
        this.f1734p = eVar;
        l0();
        C0(0);
    }

    public final boolean A0() {
        return this.f1735q.f3035a == 0;
    }

    public final boolean B0() {
        return A0() && C() == 1;
    }

    public final void C0(int i2) {
        c cVar;
        if (i2 != 0 && i2 != 1) {
            throw new IllegalArgumentException(d.d("invalid orientation:", i2));
        }
        c(null);
        c cVar2 = this.f1735q;
        if (cVar2 == null || i2 != cVar2.f3035a) {
            if (i2 == 0) {
                cVar = new c(this, 1);
            } else {
                if (i2 != 1) {
                    throw new IllegalArgumentException("invalid orientation");
                }
                cVar = new c(this, 0);
            }
            this.f1735q = cVar;
            l0();
        }
    }

    @Override // Z.L
    public final boolean L() {
        return true;
    }

    @Override // Z.L
    public final void Q(RecyclerView recyclerView) {
        e eVar = this.f1734p;
        Context context = recyclerView.getContext();
        float dimension = eVar.f3037a;
        if (dimension <= 0.0f) {
            dimension = context.getResources().getDimension(R.dimen.m3_carousel_small_item_size_min);
        }
        eVar.f3037a = dimension;
        float dimension2 = eVar.b;
        if (dimension2 <= 0.0f) {
            dimension2 = context.getResources().getDimension(R.dimen.m3_carousel_small_item_size_max);
        }
        eVar.b = dimension2;
        l0();
        recyclerView.addOnLayoutChangeListener(this.f1736r);
    }

    @Override // Z.L
    public final void R(RecyclerView recyclerView) {
        recyclerView.removeOnLayoutChangeListener(this.f1736r);
    }

    /* JADX WARN: Code duplicated, block: B:18:0x0038  */
    /* JADX WARN: Code duplicated, block: B:30:0x0051  */
    /* JADX WARN: Code duplicated, block: B:31:0x0053  */
    @Override // Z.L
    public final View S(View view, int i2, S s2, X x2) {
        byte b;
        if (v() == 0) {
            return null;
        }
        int i3 = this.f1735q.f3035a;
        if (i2 == 1) {
            b = -1;
        } else if (i2 == 2) {
            b = 1;
        } else if (i2 != 17) {
            if (i2 != 33) {
                if (i2 != 66) {
                    if (i2 != 130) {
                        Log.d("CarouselLayoutManager", "Unknown focus request:" + i2);
                    } else if (i3 == 1) {
                        b = 1;
                    }
                    b = -2147483648;
                } else if (i3 != 0) {
                    b = -2147483648;
                } else if (B0()) {
                    b = -1;
                } else {
                    b = 1;
                }
            } else if (i3 == 1) {
                b = -1;
            } else {
                b = -2147483648;
            }
        } else if (i3 != 0) {
            b = -2147483648;
        } else if (B0()) {
            b = 1;
        } else {
            b = -1;
        }
        if (b == -2147483648) {
            return null;
        }
        if (b == -1) {
            if (L.H(view) == 0) {
                return null;
            }
            int iH = L.H(u(0)) - 1;
            if (iH < 0 || iH >= B()) {
                return u(B0() ? v() - 1 : 0);
            }
            this.f1735q.a();
            throw null;
        }
        if (L.H(view) == B() - 1) {
            return null;
        }
        int iH2 = L.H(u(v() - 1)) + 1;
        if (iH2 < 0 || iH2 >= B()) {
            return u(B0() ? 0 : v() - 1);
        }
        this.f1735q.a();
        throw null;
    }

    @Override // Z.L
    public final void T(AccessibilityEvent accessibilityEvent) {
        super.T(accessibilityEvent);
        if (v() > 0) {
            accessibilityEvent.setFromIndex(L.H(u(0)));
            accessibilityEvent.setToIndex(L.H(u(v() - 1)));
        }
    }

    @Override // Z.L
    public final void W(int i2, int i3) {
        B();
    }

    @Override // Z.L
    public final void Z(int i2, int i3) {
        B();
    }

    @Override // Z.W
    public final PointF a(int i2) {
        return null;
    }

    @Override // Z.L
    public final void b0(S s2, X x2) {
        if (x2.b() > 0) {
            if ((A0() ? this.f669n : this.f670o) > 0.0f) {
                B0();
                View view = s2.i(0, Long.MAX_VALUE).f706a;
                throw new IllegalStateException("All children of a RecyclerView using CarouselLayoutManager must use MaskableFrameLayout as their root ViewGroup.");
            }
        }
        g0(s2);
    }

    @Override // Z.L
    public final void c0(X x2) {
        if (v() == 0) {
            return;
        }
        L.H(u(0));
    }

    @Override // Z.L
    public final boolean d() {
        return A0();
    }

    @Override // Z.L
    public final boolean e() {
        return !A0();
    }

    @Override // Z.L
    public final int j(X x2) {
        v();
        return 0;
    }

    @Override // Z.L
    public final int k(X x2) {
        return 0;
    }

    @Override // Z.L
    public final boolean k0(RecyclerView recyclerView, View view, Rect rect, boolean z2, boolean z3) {
        return false;
    }

    @Override // Z.L
    public final int l(X x2) {
        return 0;
    }

    @Override // Z.L
    public final int m(X x2) {
        v();
        return 0;
    }

    @Override // Z.L
    public final int m0(int i2, S s2, X x2) {
        if (!A0() || v() == 0 || i2 == 0) {
            return 0;
        }
        View view = s2.i(0, Long.MAX_VALUE).f706a;
        throw new IllegalStateException("All children of a RecyclerView using CarouselLayoutManager must use MaskableFrameLayout as their root ViewGroup.");
    }

    @Override // Z.L
    public final int n(X x2) {
        return 0;
    }

    @Override // Z.L
    public final void n0(int i2) {
    }

    @Override // Z.L
    public final int o(X x2) {
        return 0;
    }

    @Override // Z.L
    public final int o0(int i2, S s2, X x2) {
        if (!e() || v() == 0 || i2 == 0) {
            return 0;
        }
        View view = s2.i(0, Long.MAX_VALUE).f706a;
        throw new IllegalStateException("All children of a RecyclerView using CarouselLayoutManager must use MaskableFrameLayout as their root ViewGroup.");
    }

    @Override // Z.L
    public final M r() {
        return new M(-2, -2);
    }

    @Override // Z.L
    public final void x0(RecyclerView recyclerView, int i2) {
        A a2 = new A(this, recyclerView.getContext(), 1);
        a2.f859a = i2;
        y0(a2);
    }

    @Override // Z.L
    public final void y(View view, Rect rect) {
        super.y(view, rect);
        rect.centerY();
        if (A0()) {
            rect.centerX();
        }
        throw null;
    }

    @SuppressLint({"UnknownNullness"})
    public CarouselLayoutManager(Context context, AttributeSet attributeSet, int i2, int i3) {
        new b();
        this.f1736r = new View.OnLayoutChangeListener() { // from class: s0.a
            @Override // android.view.View.OnLayoutChangeListener
            public final void onLayoutChange(View view, int i4, int i5, int i6, int i7, int i8, int i9, int i10, int i11) {
                CarouselLayoutManager carouselLayoutManager = this.f3033a;
                carouselLayoutManager.getClass();
                if (i4 == i8 && i5 == i9 && i6 == i10 && i7 == i11) {
                    return;
                }
                view.post(new f(11, carouselLayoutManager));
            }
        };
        this.f1734p = new e();
        l0();
        if (attributeSet != null) {
            TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.f2839c);
            typedArrayObtainStyledAttributes.getInt(0, 0);
            l0();
            C0(typedArrayObtainStyledAttributes.getInt(0, 0));
            typedArrayObtainStyledAttributes.recycle();
        }
    }
}
