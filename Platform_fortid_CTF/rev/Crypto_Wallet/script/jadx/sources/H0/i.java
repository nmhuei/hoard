package H0;

import K.AbstractC0033z;
import K.B;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.GradientDrawable;
import android.os.Build;
import android.util.AttributeSet;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.widget.FrameLayout;
import com.fortid.cryptowallet.R;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class i extends FrameLayout {

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public static final h f223l = new h();

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public j f224a;
    public final F0.k b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f225c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final float f226d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final float f227e;
    public final int f;
    public final int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ColorStateList f228h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public PorterDuff.Mode f229i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Rect f230j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f231k;

    public i(Context context, AttributeSet attributeSet) {
        Drawable drawable;
        super(K0.a.a(context, attributeSet, 0, 0), attributeSet);
        Context context2 = getContext();
        TypedArray typedArrayObtainStyledAttributes = context2.obtainStyledAttributes(attributeSet, p016k0.a.f2860z);
        if (typedArrayObtainStyledAttributes.hasValue(6)) {
            float dimensionPixelSize = typedArrayObtainStyledAttributes.getDimensionPixelSize(6, 0);
            WeakHashMap weakHashMap = J.f401a;
            B.k(this, dimensionPixelSize);
        }
        this.f225c = typedArrayObtainStyledAttributes.getInt(2, 0);
        if (typedArrayObtainStyledAttributes.hasValue(8) || typedArrayObtainStyledAttributes.hasValue(9)) {
            this.b = F0.k.b(context2, attributeSet, 0, 0).a();
        }
        this.f226d = typedArrayObtainStyledAttributes.getFloat(3, 1.0f);
        setBackgroundTintList(A.a.F(context2, typedArrayObtainStyledAttributes, 4));
        setBackgroundTintMode(p044z0.k.g(typedArrayObtainStyledAttributes.getInt(5, -1), PorterDuff.Mode.SRC_IN));
        this.f227e = typedArrayObtainStyledAttributes.getFloat(1, 1.0f);
        this.f = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, -1);
        this.g = typedArrayObtainStyledAttributes.getDimensionPixelSize(7, -1);
        typedArrayObtainStyledAttributes.recycle();
        setOnTouchListener(f223l);
        setFocusable(true);
        if (getBackground() == null) {
            int iH = p015k.c.h(p015k.c.e(this, R.attr.colorSurface), p015k.c.e(this, R.attr.colorOnSurface), getBackgroundOverlayColorAlpha());
            F0.k kVar = this.b;
            if (kVar != null) {
                U.a aVar = j.f232t;
                F0.g gVar = new F0.g(kVar);
                gVar.l(ColorStateList.valueOf(iH));
                drawable = gVar;
            } else {
                Resources resources = getResources();
                U.a aVar2 = j.f232t;
                float dimension = resources.getDimension(R.dimen.mtrl_snackbar_background_corner_radius);
                GradientDrawable gradientDrawable = new GradientDrawable();
                gradientDrawable.setShape(0);
                gradientDrawable.setCornerRadius(dimension);
                gradientDrawable.setColor(iH);
                drawable = gradientDrawable;
            }
            ColorStateList colorStateList = this.f228h;
            if (colorStateList != null) {
                drawable.setTintList(colorStateList);
            }
            WeakHashMap weakHashMap2 = J.f401a;
            setBackground(drawable);
        }
    }

    /* JADX INFO: Access modifiers changed from: private */
    public void setBaseTransientBottomBar(j jVar) {
        this.f224a = jVar;
    }

    public float getActionTextColorAlpha() {
        return this.f227e;
    }

    public int getAnimationMode() {
        return this.f225c;
    }

    public float getBackgroundOverlayColorAlpha() {
        return this.f226d;
    }

    public int getMaxInlineActionWidth() {
        return this.g;
    }

    public int getMaxWidth() {
        return this.f;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onAttachedToWindow() {
        WindowInsets rootWindowInsets;
        super.onAttachedToWindow();
        j jVar = this.f224a;
        if (jVar != null && Build.VERSION.SDK_INT >= 29 && (rootWindowInsets = jVar.f243i.getRootWindowInsets()) != null) {
            jVar.f249o = rootWindowInsets.getMandatorySystemGestureInsets().bottom;
            jVar.e();
        }
        WeakHashMap weakHashMap = J.f401a;
        AbstractC0033z.c(this);
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        boolean z2;
        super.onDetachedFromWindow();
        j jVar = this.f224a;
        if (jVar != null) {
            n nVarJ = n.j();
            g gVar = jVar.f253s;
            synchronized (nVarJ.f260a) {
                z2 = true;
                if (!nVarJ.k(gVar)) {
                    m mVar = (m) nVarJ.f262d;
                    if (!(mVar != null && mVar.f257a.get() == gVar)) {
                        z2 = false;
                    }
                }
            }
            if (z2) {
                j.f235w.post(new d(jVar, 1));
            }
        }
    }

    @Override // android.widget.FrameLayout, android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        j jVar = this.f224a;
        if (jVar == null || !jVar.f251q) {
            return;
        }
        jVar.d();
        jVar.f251q = false;
    }

    @Override // android.widget.FrameLayout, android.view.View
    public void onMeasure(int i2, int i3) {
        super.onMeasure(i2, i3);
        int i4 = this.f;
        if (i4 <= 0 || getMeasuredWidth() <= i4) {
            return;
        }
        super.onMeasure(View.MeasureSpec.makeMeasureSpec(i4, 1073741824), i3);
    }

    public void setAnimationMode(int i2) {
        this.f225c = i2;
    }

    @Override // android.view.View
    public void setBackground(Drawable drawable) {
        setBackgroundDrawable(drawable);
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        if (drawable != null && this.f228h != null) {
            drawable = drawable.mutate();
            drawable.setTintList(this.f228h);
            drawable.setTintMode(this.f229i);
        }
        super.setBackgroundDrawable(drawable);
    }

    @Override // android.view.View
    public void setBackgroundTintList(ColorStateList colorStateList) {
        this.f228h = colorStateList;
        if (getBackground() != null) {
            Drawable drawableMutate = getBackground().mutate();
            drawableMutate.setTintList(colorStateList);
            drawableMutate.setTintMode(this.f229i);
            if (drawableMutate != getBackground()) {
                super.setBackgroundDrawable(drawableMutate);
            }
        }
    }

    @Override // android.view.View
    public void setBackgroundTintMode(PorterDuff.Mode mode) {
        this.f229i = mode;
        if (getBackground() != null) {
            Drawable drawableMutate = getBackground().mutate();
            drawableMutate.setTintMode(mode);
            if (drawableMutate != getBackground()) {
                super.setBackgroundDrawable(drawableMutate);
            }
        }
    }

    @Override // android.view.View
    public void setLayoutParams(ViewGroup.LayoutParams layoutParams) {
        super.setLayoutParams(layoutParams);
        if (this.f231k || !(layoutParams instanceof ViewGroup.MarginLayoutParams)) {
            return;
        }
        ViewGroup.MarginLayoutParams marginLayoutParams = (ViewGroup.MarginLayoutParams) layoutParams;
        this.f230j = new Rect(marginLayoutParams.leftMargin, marginLayoutParams.topMargin, marginLayoutParams.rightMargin, marginLayoutParams.bottomMargin);
        j jVar = this.f224a;
        if (jVar != null) {
            U.a aVar = j.f232t;
            jVar.e();
        }
    }

    @Override // android.view.View
    public void setOnClickListener(View.OnClickListener onClickListener) {
        setOnTouchListener(onClickListener != null ? null : f223l);
        super.setOnClickListener(onClickListener);
    }
}
