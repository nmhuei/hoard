package p013j;

import P.e;
import android.content.Context;
import android.content.res.TypedArray;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.os.Build;
import android.os.Handler;
import android.util.AttributeSet;
import android.util.Log;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ListAdapter;
import android.widget.PopupWindow;
import java.lang.reflect.Method;
import p004d.a;
import p011i.C;

/* JADX INFO: loaded from: classes.dex */
public class F0 implements C {

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public static final Method f2597A;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public static final Method f2598B;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Context f2599a;
    public ListAdapter b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public C0148s0 f2600c;
    public int f;
    public int g;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f2604i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f2605j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f2606k;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public C0 f2609n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public View f2610o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public AdapterView.OnItemClickListener f2611p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public AdapterView.OnItemSelectedListener f2612q;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final Handler f2617v;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public Rect f2619x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public boolean f2620y;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public final B f2621z;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final int f2601d = -2;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public int f2602e = -2;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f2603h = 1002;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f2607l = 0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final int f2608m = Integer.MAX_VALUE;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final B0 f2613r = new B0(this, 1);

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public final E0 f2614s = new E0(this);

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final D0 f2615t = new D0(this);

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final B0 f2616u = new B0(this, 0);

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final Rect f2618w = new Rect();

    static {
        if (Build.VERSION.SDK_INT <= 28) {
            try {
                f2597A = PopupWindow.class.getDeclaredMethod("setClipToScreenEnabled", Boolean.TYPE);
            } catch (NoSuchMethodException unused) {
                Log.i("ListPopupWindow", "Could not find method setClipToScreenEnabled() on PopupWindow. Oh well.");
            }
            try {
                f2598B = PopupWindow.class.getDeclaredMethod("setEpicenterBounds", Rect.class);
            } catch (NoSuchMethodException unused2) {
                Log.i("ListPopupWindow", "Could not find method setEpicenterBounds(Rect) on PopupWindow. Oh well.");
            }
        }
    }

    public F0(Context context, AttributeSet attributeSet, int i2) {
        int resourceId;
        this.f2599a = context;
        this.f2617v = new Handler(context.getMainLooper());
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.f1988o, i2, 0);
        this.f = typedArrayObtainStyledAttributes.getDimensionPixelOffset(0, 0);
        int dimensionPixelOffset = typedArrayObtainStyledAttributes.getDimensionPixelOffset(1, 0);
        this.g = dimensionPixelOffset;
        if (dimensionPixelOffset != 0) {
            this.f2604i = true;
        }
        typedArrayObtainStyledAttributes.recycle();
        B b = new B(context, attributeSet, i2, 0);
        TypedArray typedArrayObtainStyledAttributes2 = context.obtainStyledAttributes(attributeSet, a.f1992s, i2, 0);
        if (typedArrayObtainStyledAttributes2.hasValue(2)) {
            b.setOverlapAnchor(typedArrayObtainStyledAttributes2.getBoolean(2, false));
        }
        b.setBackgroundDrawable((!typedArrayObtainStyledAttributes2.hasValue(0) || (resourceId = typedArrayObtainStyledAttributes2.getResourceId(0, 0)) == 0) ? typedArrayObtainStyledAttributes2.getDrawable(0) : e.s(context, resourceId));
        typedArrayObtainStyledAttributes2.recycle();
        this.f2621z = b;
        b.setInputMethodMode(1);
    }

    @Override // p011i.C
    public final boolean b() {
        return this.f2621z.isShowing();
    }

    public final void c(int i2) {
        this.f = i2;
    }

    public final int d() {
        return this.f;
    }

    @Override // p011i.C
    public final void dismiss() {
        B b = this.f2621z;
        b.dismiss();
        b.setContentView(null);
        this.f2600c = null;
        this.f2617v.removeCallbacks(this.f2613r);
    }

    @Override // p011i.C
    public final C0148s0 e() {
        return this.f2600c;
    }

    @Override // p011i.C
    public final void h() {
        int i2;
        int iMakeMeasureSpec;
        int paddingBottom;
        C0148s0 c0148s0;
        C0148s0 c0148s1 = this.f2600c;
        B b = this.f2621z;
        Context context = this.f2599a;
        if (c0148s1 == null) {
            C0148s0 c0148s0Q = q(context, !this.f2620y);
            this.f2600c = c0148s0Q;
            c0148s0Q.setAdapter(this.b);
            this.f2600c.setOnItemClickListener(this.f2611p);
            this.f2600c.setFocusable(true);
            this.f2600c.setFocusableInTouchMode(true);
            this.f2600c.setOnItemSelectedListener(new C0160y0(this));
            this.f2600c.setOnScrollListener(this.f2615t);
            AdapterView.OnItemSelectedListener onItemSelectedListener = this.f2612q;
            if (onItemSelectedListener != null) {
                this.f2600c.setOnItemSelectedListener(onItemSelectedListener);
            }
            b.setContentView(this.f2600c);
        }
        Drawable background = b.getBackground();
        Rect rect = this.f2618w;
        if (background != null) {
            background.getPadding(rect);
            int i3 = rect.top;
            i2 = rect.bottom + i3;
            if (!this.f2604i) {
                this.g = -i3;
            }
        } else {
            rect.setEmpty();
            i2 = 0;
        }
        int iA = AbstractC0162z0.a(b, this.f2610o, this.g, b.getInputMethodMode() == 2);
        int i4 = this.f2601d;
        if (i4 == -1) {
            paddingBottom = iA + i2;
        } else {
            int i5 = this.f2602e;
            if (i5 != -2) {
                iMakeMeasureSpec = i5 != -1 ? View.MeasureSpec.makeMeasureSpec(i5, 1073741824) : View.MeasureSpec.makeMeasureSpec(context.getResources().getDisplayMetrics().widthPixels - (rect.left + rect.right), 1073741824);
            } else {
                iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(context.getResources().getDisplayMetrics().widthPixels - (rect.left + rect.right), Integer.MIN_VALUE);
            }
            int iA2 = this.f2600c.a(iMakeMeasureSpec, iA);
            paddingBottom = iA2 + (iA2 > 0 ? this.f2600c.getPaddingBottom() + this.f2600c.getPaddingTop() + i2 : 0);
        }
        boolean z2 = this.f2621z.getInputMethodMode() == 2;
        b.setWindowLayoutType(this.f2603h);
        if (b.isShowing()) {
            if (this.f2610o.isAttachedToWindow()) {
                int width = this.f2602e;
                if (width == -1) {
                    width = -1;
                } else if (width == -2) {
                    width = this.f2610o.getWidth();
                }
                if (i4 == -1) {
                    i4 = z2 ? paddingBottom : -1;
                    if (z2) {
                        b.setWidth(this.f2602e == -1 ? -1 : 0);
                        b.setHeight(0);
                    } else {
                        b.setWidth(this.f2602e == -1 ? -1 : 0);
                        b.setHeight(-1);
                    }
                } else if (i4 == -2) {
                    i4 = paddingBottom;
                }
                b.setOutsideTouchable(true);
                View view = this.f2610o;
                int i6 = this.f;
                int i7 = this.g;
                if (width < 0) {
                    width = -1;
                }
                b.update(view, i6, i7, width, i4 < 0 ? -1 : i4);
                return;
            }
            return;
        }
        int width2 = this.f2602e;
        if (width2 == -1) {
            width2 = -1;
        } else if (width2 == -2) {
            width2 = this.f2610o.getWidth();
        }
        if (i4 == -1) {
            i4 = -1;
        } else if (i4 == -2) {
            i4 = paddingBottom;
        }
        b.setWidth(width2);
        b.setHeight(i4);
        if (Build.VERSION.SDK_INT <= 28) {
            Method method = f2597A;
            if (method != null) {
                try {
                    method.invoke(b, Boolean.TRUE);
                } catch (Exception unused) {
                    Log.i("ListPopupWindow", "Could not call setClipToScreenEnabled() on PopupWindow. Oh well.");
                }
            }
        } else {
            A0.b(b, true);
        }
        b.setOutsideTouchable(true);
        b.setTouchInterceptor(this.f2614s);
        if (this.f2606k) {
            b.setOverlapAnchor(this.f2605j);
        }
        if (Build.VERSION.SDK_INT <= 28) {
            Method method2 = f2598B;
            if (method2 != null) {
                try {
                    method2.invoke(b, this.f2619x);
                } catch (Exception e2) {
                    Log.e("ListPopupWindow", "Could not invoke setEpicenterBounds on PopupWindow", e2);
                }
            }
        } else {
            A0.a(b, this.f2619x);
        }
        b.showAsDropDown(this.f2610o, this.f, this.g, this.f2607l);
        this.f2600c.setSelection(-1);
        if ((!this.f2620y || this.f2600c.isInTouchMode()) && (c0148s0 = this.f2600c) != null) {
            c0148s0.setListSelectionHidden(true);
            c0148s0.requestLayout();
        }
        if (this.f2620y) {
            return;
        }
        this.f2617v.post(this.f2616u);
    }

    public final int i() {
        if (this.f2604i) {
            return this.g;
        }
        return 0;
    }

    public final void k(Drawable drawable) {
        this.f2621z.setBackgroundDrawable(drawable);
    }

    public final void l(int i2) {
        this.g = i2;
        this.f2604i = true;
    }

    public final Drawable m() {
        return this.f2621z.getBackground();
    }

    public void n(ListAdapter listAdapter) {
        C0 c2 = this.f2609n;
        if (c2 == null) {
            this.f2609n = new C0(this);
        } else {
            ListAdapter listAdapter2 = this.b;
            if (listAdapter2 != null) {
                listAdapter2.unregisterDataSetObserver(c2);
            }
        }
        this.b = listAdapter;
        if (listAdapter != null) {
            listAdapter.registerDataSetObserver(this.f2609n);
        }
        C0148s0 c0148s0 = this.f2600c;
        if (c0148s0 != null) {
            c0148s0.setAdapter(this.b);
        }
    }

    public C0148s0 q(Context context, boolean z2) {
        return new C0148s0(context, z2);
    }

    public final void r(int i2) {
        Drawable background = this.f2621z.getBackground();
        if (background == null) {
            this.f2602e = i2;
            return;
        }
        Rect rect = this.f2618w;
        background.getPadding(rect);
        this.f2602e = rect.left + rect.right + i2;
    }
}
