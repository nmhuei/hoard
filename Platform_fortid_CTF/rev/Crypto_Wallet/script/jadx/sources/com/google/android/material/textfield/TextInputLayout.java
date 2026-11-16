package com.google.android.material.textfield;

import C0.d;
import F0.e;
import F0.f;
import F0.g;
import F0.i;
import F0.j;
import F0.k;
import I0.B;
import I0.C;
import I0.C0006g;
import I0.C0007h;
import I0.E;
import I0.F;
import I0.G;
import I0.H;
import I0.I;
import I0.n;
import I0.p;
import I0.s;
import I0.v;
import I0.w;
import I0.z;
import K.C0018j;
import K.D;
import K.J;
import K0.a;
import android.R;
import android.animation.ValueAnimator;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Configuration;
import android.content.res.TypedArray;
import android.graphics.Bitmap;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.LayerDrawable;
import android.graphics.drawable.RippleDrawable;
import android.graphics.drawable.StateListDrawable;
import android.os.Build;
import android.os.Parcelable;
import android.text.Editable;
import android.text.TextPaint;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.Log;
import android.util.SparseArray;
import android.util.TypedValue;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewStructure;
import android.view.ViewTreeObserver;
import android.view.animation.LinearInterpolator;
import android.widget.AutoCompleteTextView;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.google.android.material.internal.CheckableImageButton;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.Locale;
import java.util.WeakHashMap;
import p005d0.h;
import p005d0.q;
import p013j.AbstractC0137m0;
import p013j.C0117c0;
import p013j.C0151u;
import p015k.c;
import p044z0.b;

/* JADX INFO: loaded from: classes.dex */
public class TextInputLayout extends LinearLayout implements ViewTreeObserver.OnGlobalLayoutListener {

    /* JADX INFO: renamed from: C0, reason: collision with root package name */
    public static final int[][] f1869C0 = {new int[]{R.attr.state_pressed}, new int[0]};

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public ColorStateList f1870A;
    public boolean A0;

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public ColorStateList f1871B;

    /* JADX INFO: renamed from: B0, reason: collision with root package name */
    public boolean f1872B0;

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public boolean f1873C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public CharSequence f1874D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public boolean f1875E;
    public g F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public g f1876G;

    /* JADX INFO: renamed from: H, reason: collision with root package name */
    public StateListDrawable f1877H;

    /* JADX INFO: renamed from: I, reason: collision with root package name */
    public boolean f1878I;

    /* JADX INFO: renamed from: J, reason: collision with root package name */
    public g f1879J;

    /* JADX INFO: renamed from: K, reason: collision with root package name */
    public g f1880K;

    /* JADX INFO: renamed from: L, reason: collision with root package name */
    public k f1881L;

    /* JADX INFO: renamed from: M, reason: collision with root package name */
    public boolean f1882M;

    /* JADX INFO: renamed from: N, reason: collision with root package name */
    public final int f1883N;

    /* JADX INFO: renamed from: O, reason: collision with root package name */
    public int f1884O;

    /* JADX INFO: renamed from: P, reason: collision with root package name */
    public int f1885P;

    /* JADX INFO: renamed from: Q, reason: collision with root package name */
    public int f1886Q;

    /* JADX INFO: renamed from: R, reason: collision with root package name */
    public int f1887R;

    /* JADX INFO: renamed from: S, reason: collision with root package name */
    public int f1888S;

    /* JADX INFO: renamed from: T, reason: collision with root package name */
    public int f1889T;

    /* JADX INFO: renamed from: U, reason: collision with root package name */
    public int f1890U;

    /* JADX INFO: renamed from: V, reason: collision with root package name */
    public final Rect f1891V;

    /* JADX INFO: renamed from: W, reason: collision with root package name */
    public final Rect f1892W;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final FrameLayout f1893a;

    /* JADX INFO: renamed from: a0, reason: collision with root package name */
    public final RectF f1894a0;
    public final B b;

    /* JADX INFO: renamed from: b0, reason: collision with root package name */
    public Typeface f1895b0;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final s f1896c;

    /* JADX INFO: renamed from: c0, reason: collision with root package name */
    public ColorDrawable f1897c0;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public EditText f1898d;

    /* JADX INFO: renamed from: d0, reason: collision with root package name */
    public int f1899d0;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public CharSequence f1900e;

    /* JADX INFO: renamed from: e0, reason: collision with root package name */
    public final LinkedHashSet f1901e0;
    public int f;

    /* JADX INFO: renamed from: f0, reason: collision with root package name */
    public ColorDrawable f1902f0;
    public int g;
    public int g0;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f1903h;

    /* JADX INFO: renamed from: h0, reason: collision with root package name */
    public Drawable f1904h0;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f1905i;

    /* JADX INFO: renamed from: i0, reason: collision with root package name */
    public ColorStateList f1906i0;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final w f1907j;

    /* JADX INFO: renamed from: j0, reason: collision with root package name */
    public ColorStateList f1908j0;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f1909k;

    /* JADX INFO: renamed from: k0, reason: collision with root package name */
    public int f1910k0;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int f1911l;

    /* JADX INFO: renamed from: l0, reason: collision with root package name */
    public int f1912l0;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f1913m;

    /* JADX INFO: renamed from: m0, reason: collision with root package name */
    public int f1914m0;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public H f1915n;

    /* JADX INFO: renamed from: n0, reason: collision with root package name */
    public ColorStateList f1916n0;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public C0117c0 f1917o;

    /* JADX INFO: renamed from: o0, reason: collision with root package name */
    public int f1918o0;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f1919p;

    /* JADX INFO: renamed from: p0, reason: collision with root package name */
    public int f1920p0;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f1921q;

    /* JADX INFO: renamed from: q0, reason: collision with root package name */
    public int f1922q0;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public CharSequence f1923r;

    /* JADX INFO: renamed from: r0, reason: collision with root package name */
    public int f1924r0;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f1925s;

    /* JADX INFO: renamed from: s0, reason: collision with root package name */
    public int f1926s0;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public C0117c0 f1927t;

    /* JADX INFO: renamed from: t0, reason: collision with root package name */
    public int f1928t0;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public ColorStateList f1929u;

    /* JADX INFO: renamed from: u0, reason: collision with root package name */
    public boolean f1930u0;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public int f1931v;
    public final b v0;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public h f1932w;

    /* JADX INFO: renamed from: w0, reason: collision with root package name */
    public boolean f1933w0;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public h f1934x;

    /* JADX INFO: renamed from: x0, reason: collision with root package name */
    public boolean f1935x0;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public ColorStateList f1936y;

    /* JADX INFO: renamed from: y0, reason: collision with root package name */
    public ValueAnimator f1937y0;

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public ColorStateList f1938z;

    /* JADX INFO: renamed from: z0, reason: collision with root package name */
    public boolean f1939z0;

    public TextInputLayout(Context context, AttributeSet attributeSet) {
        super(a.a(context, attributeSet, com.fortid.cryptowallet.R.attr.textInputStyle, com.fortid.cryptowallet.R.style.Widget_Design_TextInputLayout), attributeSet, com.fortid.cryptowallet.R.attr.textInputStyle);
        this.f = -1;
        this.g = -1;
        this.f1903h = -1;
        this.f1905i = -1;
        this.f1907j = new w(this);
        this.f1915n = new C(0);
        this.f1891V = new Rect();
        this.f1892W = new Rect();
        this.f1894a0 = new RectF();
        this.f1901e0 = new LinkedHashSet();
        b bVar = new b(this);
        this.v0 = bVar;
        this.f1872B0 = false;
        Context context2 = getContext();
        setOrientation(1);
        setWillNotDraw(false);
        setAddStatesFromChildren(true);
        FrameLayout frameLayout = new FrameLayout(context2);
        this.f1893a = frameLayout;
        frameLayout.setAddStatesFromChildren(true);
        LinearInterpolator linearInterpolator = p018l0.a.f2874a;
        bVar.f3519Q = linearInterpolator;
        bVar.h(false);
        bVar.f3518P = linearInterpolator;
        bVar.h(false);
        if (bVar.g != 8388659) {
            bVar.g = 8388659;
            bVar.h(false);
        }
        int[] iArr = p016k0.a.f2836C;
        p044z0.k.a(context2, attributeSet, com.fortid.cryptowallet.R.attr.textInputStyle, com.fortid.cryptowallet.R.style.Widget_Design_TextInputLayout);
        p044z0.k.b(context2, attributeSet, iArr, com.fortid.cryptowallet.R.attr.textInputStyle, com.fortid.cryptowallet.R.style.Widget_Design_TextInputLayout, 22, 20, 40, 45, 49);
        TypedArray typedArrayObtainStyledAttributes = context2.obtainStyledAttributes(attributeSet, iArr, com.fortid.cryptowallet.R.attr.textInputStyle, com.fortid.cryptowallet.R.style.Widget_Design_TextInputLayout);
        C0018j c0018j = new C0018j(context2, typedArrayObtainStyledAttributes);
        B b = new B(this, c0018j);
        this.b = b;
        this.f1873C = typedArrayObtainStyledAttributes.getBoolean(48, true);
        setHint(typedArrayObtainStyledAttributes.getText(4));
        this.f1935x0 = typedArrayObtainStyledAttributes.getBoolean(47, true);
        this.f1933w0 = typedArrayObtainStyledAttributes.getBoolean(42, true);
        if (typedArrayObtainStyledAttributes.hasValue(6)) {
            setMinEms(typedArrayObtainStyledAttributes.getInt(6, -1));
        } else if (typedArrayObtainStyledAttributes.hasValue(3)) {
            setMinWidth(typedArrayObtainStyledAttributes.getDimensionPixelSize(3, -1));
        }
        if (typedArrayObtainStyledAttributes.hasValue(5)) {
            setMaxEms(typedArrayObtainStyledAttributes.getInt(5, -1));
        } else if (typedArrayObtainStyledAttributes.hasValue(2)) {
            setMaxWidth(typedArrayObtainStyledAttributes.getDimensionPixelSize(2, -1));
        }
        this.f1881L = k.b(context2, attributeSet, com.fortid.cryptowallet.R.attr.textInputStyle, com.fortid.cryptowallet.R.style.Widget_Design_TextInputLayout).a();
        this.f1883N = context2.getResources().getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_textinput_box_label_cutout_padding);
        this.f1885P = typedArrayObtainStyledAttributes.getDimensionPixelOffset(9, 0);
        this.f1887R = typedArrayObtainStyledAttributes.getDimensionPixelSize(16, context2.getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.mtrl_textinput_box_stroke_width_default));
        this.f1888S = typedArrayObtainStyledAttributes.getDimensionPixelSize(17, context2.getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.mtrl_textinput_box_stroke_width_focused));
        this.f1886Q = this.f1887R;
        float dimension = typedArrayObtainStyledAttributes.getDimension(13, -1.0f);
        float dimension2 = typedArrayObtainStyledAttributes.getDimension(12, -1.0f);
        float dimension3 = typedArrayObtainStyledAttributes.getDimension(10, -1.0f);
        float dimension4 = typedArrayObtainStyledAttributes.getDimension(11, -1.0f);
        j jVarE = this.f1881L.e();
        if (dimension >= 0.0f) {
            jVarE.f128e = new F0.a(dimension);
        }
        if (dimension2 >= 0.0f) {
            jVarE.f = new F0.a(dimension2);
        }
        if (dimension3 >= 0.0f) {
            jVarE.g = new F0.a(dimension3);
        }
        if (dimension4 >= 0.0f) {
            jVarE.f129h = new F0.a(dimension4);
        }
        this.f1881L = jVarE.a();
        ColorStateList colorStateListE = A.a.E(context2, c0018j, 7);
        if (colorStateListE != null) {
            int defaultColor = colorStateListE.getDefaultColor();
            this.f1918o0 = defaultColor;
            this.f1890U = defaultColor;
            if (colorStateListE.isStateful()) {
                this.f1920p0 = colorStateListE.getColorForState(new int[]{-16842910}, -1);
                this.f1922q0 = colorStateListE.getColorForState(new int[]{R.attr.state_focused, R.attr.state_enabled}, -1);
                this.f1924r0 = colorStateListE.getColorForState(new int[]{R.attr.state_hovered, R.attr.state_enabled}, -1);
            } else {
                this.f1922q0 = this.f1918o0;
                ColorStateList colorStateListD = A.a.D(context2, com.fortid.cryptowallet.R.color.mtrl_filled_background_color);
                this.f1920p0 = colorStateListD.getColorForState(new int[]{-16842910}, -1);
                this.f1924r0 = colorStateListD.getColorForState(new int[]{R.attr.state_hovered}, -1);
            }
        } else {
            this.f1890U = 0;
            this.f1918o0 = 0;
            this.f1920p0 = 0;
            this.f1922q0 = 0;
            this.f1924r0 = 0;
        }
        if (typedArrayObtainStyledAttributes.hasValue(1)) {
            ColorStateList colorStateListG = c0018j.g(1);
            this.f1908j0 = colorStateListG;
            this.f1906i0 = colorStateListG;
        }
        ColorStateList colorStateListE2 = A.a.E(context2, c0018j, 14);
        this.f1914m0 = typedArrayObtainStyledAttributes.getColor(14, 0);
        this.f1910k0 = context2.getColor(com.fortid.cryptowallet.R.color.mtrl_textinput_default_box_stroke_color);
        this.f1926s0 = context2.getColor(com.fortid.cryptowallet.R.color.mtrl_textinput_disabled_color);
        this.f1912l0 = context2.getColor(com.fortid.cryptowallet.R.color.mtrl_textinput_hovered_box_stroke_color);
        if (colorStateListE2 != null) {
            setBoxStrokeColorStateList(colorStateListE2);
        }
        if (typedArrayObtainStyledAttributes.hasValue(15)) {
            setBoxStrokeErrorColor(A.a.E(context2, c0018j, 15));
        }
        if (typedArrayObtainStyledAttributes.getResourceId(49, -1) != -1) {
            setHintTextAppearance(typedArrayObtainStyledAttributes.getResourceId(49, 0));
        }
        this.f1870A = c0018j.g(24);
        this.f1871B = c0018j.g(25);
        int resourceId = typedArrayObtainStyledAttributes.getResourceId(40, 0);
        CharSequence text = typedArrayObtainStyledAttributes.getText(35);
        int i2 = typedArrayObtainStyledAttributes.getInt(34, 1);
        boolean z2 = typedArrayObtainStyledAttributes.getBoolean(36, false);
        int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(45, 0);
        boolean z3 = typedArrayObtainStyledAttributes.getBoolean(44, false);
        CharSequence text2 = typedArrayObtainStyledAttributes.getText(43);
        int resourceId3 = typedArrayObtainStyledAttributes.getResourceId(57, 0);
        CharSequence text3 = typedArrayObtainStyledAttributes.getText(56);
        boolean z4 = typedArrayObtainStyledAttributes.getBoolean(18, false);
        setCounterMaxLength(typedArrayObtainStyledAttributes.getInt(19, -1));
        this.f1921q = typedArrayObtainStyledAttributes.getResourceId(22, 0);
        this.f1919p = typedArrayObtainStyledAttributes.getResourceId(20, 0);
        setBoxBackgroundMode(typedArrayObtainStyledAttributes.getInt(8, 0));
        setErrorContentDescription(text);
        setErrorAccessibilityLiveRegion(i2);
        setCounterOverflowTextAppearance(this.f1919p);
        setHelperTextTextAppearance(resourceId2);
        setErrorTextAppearance(resourceId);
        setCounterTextAppearance(this.f1921q);
        setPlaceholderText(text3);
        setPlaceholderTextAppearance(resourceId3);
        if (typedArrayObtainStyledAttributes.hasValue(41)) {
            setErrorTextColor(c0018j.g(41));
        }
        if (typedArrayObtainStyledAttributes.hasValue(46)) {
            setHelperTextColor(c0018j.g(46));
        }
        if (typedArrayObtainStyledAttributes.hasValue(50)) {
            setHintTextColor(c0018j.g(50));
        }
        if (typedArrayObtainStyledAttributes.hasValue(23)) {
            setCounterTextColor(c0018j.g(23));
        }
        if (typedArrayObtainStyledAttributes.hasValue(21)) {
            setCounterOverflowTextColor(c0018j.g(21));
        }
        if (typedArrayObtainStyledAttributes.hasValue(58)) {
            setPlaceholderTextColor(c0018j.g(58));
        }
        s sVar = new s(this, c0018j);
        this.f1896c = sVar;
        boolean z5 = typedArrayObtainStyledAttributes.getBoolean(0, true);
        c0018j.s();
        setImportantForAccessibility(2);
        D.b(this, 1);
        frameLayout.addView(b);
        frameLayout.addView(sVar);
        addView(frameLayout);
        setEnabled(z5);
        setHelperTextEnabled(z3);
        setErrorEnabled(z2);
        setCounterEnabled(z4);
        setHelperText(text2);
    }

    private Drawable getEditTextBoxBackground() {
        EditText editText = this.f1898d;
        if (!(editText instanceof AutoCompleteTextView) || A.a.V(editText)) {
            return this.F;
        }
        int iE = c.e(this.f1898d, com.fortid.cryptowallet.R.attr.colorControlHighlight);
        int i2 = this.f1884O;
        int[][] iArr = f1869C0;
        if (i2 != 2) {
            if (i2 != 1) {
                return null;
            }
            g gVar = this.F;
            int i3 = this.f1890U;
            return new RippleDrawable(new ColorStateList(iArr, new int[]{c.h(iE, i3, 0.1f), i3}), gVar, gVar);
        }
        Context context = getContext();
        g gVar2 = this.F;
        TypedValue typedValueN0 = A.a.n0(context, com.fortid.cryptowallet.R.attr.colorSurface, "TextInputLayout");
        int i4 = typedValueN0.resourceId;
        int color = i4 != 0 ? context.getColor(i4) : typedValueN0.data;
        g gVar3 = new g(gVar2.f105a.f91a);
        int iH = c.h(iE, color, 0.1f);
        gVar3.l(new ColorStateList(iArr, new int[]{iH, 0}));
        gVar3.setTint(color);
        ColorStateList colorStateList = new ColorStateList(iArr, new int[]{iH, color});
        g gVar4 = new g(gVar2.f105a.f91a);
        gVar4.setTint(-1);
        return new LayerDrawable(new Drawable[]{new RippleDrawable(colorStateList, gVar3, gVar4), gVar2});
    }

    private Drawable getOrCreateFilledDropDownMenuBackground() {
        if (this.f1877H == null) {
            StateListDrawable stateListDrawable = new StateListDrawable();
            this.f1877H = stateListDrawable;
            stateListDrawable.addState(new int[]{R.attr.state_above_anchor}, getOrCreateOutlinedDropDownMenuBackground());
            this.f1877H.addState(new int[0], f(false));
        }
        return this.f1877H;
    }

    private Drawable getOrCreateOutlinedDropDownMenuBackground() {
        if (this.f1876G == null) {
            this.f1876G = f(true);
        }
        return this.f1876G;
    }

    public static void k(ViewGroup viewGroup, boolean z2) {
        int childCount = viewGroup.getChildCount();
        for (int i2 = 0; i2 < childCount; i2++) {
            View childAt = viewGroup.getChildAt(i2);
            childAt.setEnabled(z2);
            if (childAt instanceof ViewGroup) {
                k((ViewGroup) childAt, z2);
            }
        }
    }

    private void setEditText(EditText editText) {
        if (this.f1898d != null) {
            throw new IllegalArgumentException("We already have an EditText, can only have one");
        }
        if (getEndIconMode() != 3 && !(editText instanceof TextInputEditText)) {
            Log.i("TextInputLayout", "EditText added is not a TextInputEditText. Please switch to using that class instead.");
        }
        this.f1898d = editText;
        int i2 = this.f;
        if (i2 != -1) {
            setMinEms(i2);
        } else {
            setMinWidth(this.f1903h);
        }
        int i3 = this.g;
        if (i3 != -1) {
            setMaxEms(i3);
        } else {
            setMaxWidth(this.f1905i);
        }
        this.f1878I = false;
        i();
        setTextInputAccessibilityDelegate(new G(this));
        Typeface typeface = this.f1898d.getTypeface();
        b bVar = this.v0;
        bVar.m(typeface);
        float textSize = this.f1898d.getTextSize();
        if (bVar.f3539h != textSize) {
            bVar.f3539h = textSize;
            bVar.h(false);
        }
        int i4 = Build.VERSION.SDK_INT;
        float letterSpacing = this.f1898d.getLetterSpacing();
        if (bVar.f3525W != letterSpacing) {
            bVar.f3525W = letterSpacing;
            bVar.h(false);
        }
        int gravity = this.f1898d.getGravity();
        int i5 = (gravity & (-113)) | 48;
        if (bVar.g != i5) {
            bVar.g = i5;
            bVar.h(false);
        }
        if (bVar.f != gravity) {
            bVar.f = gravity;
            bVar.h(false);
        }
        WeakHashMap weakHashMap = J.f401a;
        this.f1928t0 = editText.getMinimumHeight();
        this.f1898d.addTextChangedListener(new I0.D(this, editText));
        if (this.f1906i0 == null) {
            this.f1906i0 = this.f1898d.getHintTextColors();
        }
        if (this.f1873C) {
            if (TextUtils.isEmpty(this.f1874D)) {
                CharSequence hint = this.f1898d.getHint();
                this.f1900e = hint;
                setHint(hint);
                this.f1898d.setHint((CharSequence) null);
            }
            this.f1875E = true;
        }
        if (i4 >= 29) {
            p();
        }
        if (this.f1917o != null) {
            n(this.f1898d.getText());
        }
        r();
        this.f1907j.b();
        this.b.bringToFront();
        s sVar = this.f1896c;
        sVar.bringToFront();
        Iterator it = this.f1901e0.iterator();
        while (it.hasNext()) {
            ((p) it.next()).a(this);
        }
        sVar.m();
        if (!isEnabled()) {
            editText.setEnabled(false);
        }
        u(false, true);
    }

    private void setHintInternal(CharSequence charSequence) {
        if (TextUtils.equals(charSequence, this.f1874D)) {
            return;
        }
        this.f1874D = charSequence;
        b bVar = this.v0;
        if (charSequence == null || !TextUtils.equals(bVar.f3504A, charSequence)) {
            bVar.f3504A = charSequence;
            bVar.f3505B = null;
            Bitmap bitmap = bVar.f3508E;
            if (bitmap != null) {
                bitmap.recycle();
                bVar.f3508E = null;
            }
            bVar.h(false);
        }
        if (this.f1930u0) {
            return;
        }
        j();
    }

    private void setPlaceholderTextEnabled(boolean z2) {
        if (this.f1925s == z2) {
            return;
        }
        if (z2) {
            C0117c0 c0117c0 = this.f1927t;
            if (c0117c0 != null) {
                this.f1893a.addView(c0117c0);
                this.f1927t.setVisibility(0);
            }
        } else {
            C0117c0 c0117c1 = this.f1927t;
            if (c0117c1 != null) {
                c0117c1.setVisibility(8);
            }
            this.f1927t = null;
        }
        this.f1925s = z2;
    }

    public final void a(float f) {
        int i2 = 0;
        b bVar = this.v0;
        if (bVar.b == f) {
            return;
        }
        if (this.f1937y0 == null) {
            ValueAnimator valueAnimator = new ValueAnimator();
            this.f1937y0 = valueAnimator;
            valueAnimator.setInterpolator(A.a.m0(getContext(), com.fortid.cryptowallet.R.attr.motionEasingEmphasizedInterpolator, p018l0.a.b));
            this.f1937y0.setDuration(A.a.l0(getContext(), com.fortid.cryptowallet.R.attr.motionDurationMedium4, 167));
            this.f1937y0.addUpdateListener(new F(i2, this));
        }
        this.f1937y0.setFloatValues(bVar.b, f);
        this.f1937y0.start();
    }

    @Override // android.view.ViewGroup
    public final void addView(View view, int i2, ViewGroup.LayoutParams layoutParams) {
        if (!(view instanceof EditText)) {
            super.addView(view, i2, layoutParams);
            return;
        }
        FrameLayout.LayoutParams layoutParams2 = new FrameLayout.LayoutParams(layoutParams);
        layoutParams2.gravity = (layoutParams2.gravity & (-113)) | 16;
        FrameLayout frameLayout = this.f1893a;
        frameLayout.addView(view, layoutParams2);
        frameLayout.setLayoutParams(layoutParams);
        t();
        setEditText((EditText) view);
    }

    public final void b() {
        int i2;
        int i3;
        g gVar = this.F;
        if (gVar == null) {
            return;
        }
        k kVar = gVar.f105a.f91a;
        k kVar2 = this.f1881L;
        if (kVar != kVar2) {
            gVar.setShapeAppearanceModel(kVar2);
        }
        if (this.f1884O == 2 && (i2 = this.f1886Q) > -1 && (i3 = this.f1889T) != 0) {
            g gVar2 = this.F;
            gVar2.f105a.f97j = i2;
            gVar2.invalidateSelf();
            ColorStateList colorStateListValueOf = ColorStateList.valueOf(i3);
            f fVar = gVar2.f105a;
            if (fVar.f93d != colorStateListValueOf) {
                fVar.f93d = colorStateListValueOf;
                gVar2.onStateChange(gVar2.getState());
            }
        }
        int iB = this.f1890U;
        if (this.f1884O == 1) {
            iB = C.a.b(this.f1890U, c.d(getContext(), com.fortid.cryptowallet.R.attr.colorSurface, 0));
        }
        this.f1890U = iB;
        this.F.l(ColorStateList.valueOf(iB));
        g gVar3 = this.f1879J;
        if (gVar3 != null && this.f1880K != null) {
            if (this.f1886Q > -1 && this.f1889T != 0) {
                gVar3.l(this.f1898d.isFocused() ? ColorStateList.valueOf(this.f1910k0) : ColorStateList.valueOf(this.f1889T));
                this.f1880K.l(ColorStateList.valueOf(this.f1889T));
            }
            invalidate();
        }
        s();
    }

    public final int c() {
        float fD;
        if (!this.f1873C) {
            return 0;
        }
        int i2 = this.f1884O;
        b bVar = this.v0;
        if (i2 == 0) {
            fD = bVar.d();
        } else {
            if (i2 != 2) {
                return 0;
            }
            fD = bVar.d() / 2.0f;
        }
        return (int) fD;
    }

    public final h d() {
        h hVar = new h();
        hVar.f2047c = A.a.l0(getContext(), com.fortid.cryptowallet.R.attr.motionDurationShort2, 87);
        hVar.f2048d = A.a.m0(getContext(), com.fortid.cryptowallet.R.attr.motionEasingLinearInterpolator, p018l0.a.f2874a);
        return hVar;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchProvideAutofillStructure(ViewStructure viewStructure, int i2) {
        EditText editText = this.f1898d;
        if (editText == null) {
            super.dispatchProvideAutofillStructure(viewStructure, i2);
            return;
        }
        if (this.f1900e != null) {
            boolean z2 = this.f1875E;
            this.f1875E = false;
            CharSequence hint = editText.getHint();
            this.f1898d.setHint(this.f1900e);
            try {
                super.dispatchProvideAutofillStructure(viewStructure, i2);
                return;
            } finally {
                this.f1898d.setHint(hint);
                this.f1875E = z2;
            }
        }
        viewStructure.setAutofillId(getAutofillId());
        onProvideAutofillStructure(viewStructure, i2);
        onProvideAutofillVirtualStructure(viewStructure, i2);
        FrameLayout frameLayout = this.f1893a;
        viewStructure.setChildCount(frameLayout.getChildCount());
        for (int i3 = 0; i3 < frameLayout.getChildCount(); i3++) {
            View childAt = frameLayout.getChildAt(i3);
            ViewStructure viewStructureNewChild = viewStructure.newChild(i3);
            childAt.dispatchProvideAutofillStructure(viewStructureNewChild, i2);
            if (childAt == this.f1898d) {
                viewStructureNewChild.setHint(getHint());
            }
        }
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void dispatchRestoreInstanceState(SparseArray sparseArray) {
        this.A0 = true;
        super.dispatchRestoreInstanceState(sparseArray);
        this.A0 = false;
    }

    @Override // android.view.View
    public final void draw(Canvas canvas) {
        g gVar;
        int i2;
        super.draw(canvas);
        boolean z2 = this.f1873C;
        b bVar = this.v0;
        if (z2) {
            bVar.getClass();
            int iSave = canvas.save();
            if (bVar.f3505B != null) {
                RectF rectF = bVar.f3536e;
                if (rectF.width() > 0.0f && rectF.height() > 0.0f) {
                    TextPaint textPaint = bVar.f3516N;
                    textPaint.setTextSize(bVar.f3509G);
                    float f = bVar.f3547p;
                    float f2 = bVar.f3548q;
                    float f3 = bVar.F;
                    if (f3 != 1.0f) {
                        canvas.scale(f3, f3, f, f2);
                    }
                    if (bVar.f3535d0 <= 1 || bVar.f3506C) {
                        canvas.translate(f, f2);
                        bVar.f3527Y.draw(canvas);
                    } else {
                        float lineStart = bVar.f3547p - bVar.f3527Y.getLineStart(0);
                        int alpha = textPaint.getAlpha();
                        canvas.translate(lineStart, f2);
                        float f4 = alpha;
                        textPaint.setAlpha((int) (bVar.f3531b0 * f4));
                        int i3 = Build.VERSION.SDK_INT;
                        if (i3 >= 31) {
                            float f5 = bVar.f3510H;
                            float f6 = bVar.f3511I;
                            float f7 = bVar.f3512J;
                            int i4 = bVar.f3513K;
                            textPaint.setShadowLayer(f5, f6, f7, C.a.d(i4, (textPaint.getAlpha() * Color.alpha(i4)) / 255));
                        }
                        bVar.f3527Y.draw(canvas);
                        textPaint.setAlpha((int) (bVar.f3530a0 * f4));
                        if (i3 >= 31) {
                            float f8 = bVar.f3510H;
                            float f9 = bVar.f3511I;
                            float f10 = bVar.f3512J;
                            int i5 = bVar.f3513K;
                            textPaint.setShadowLayer(f8, f9, f10, C.a.d(i5, (Color.alpha(i5) * textPaint.getAlpha()) / 255));
                        }
                        int lineBaseline = bVar.f3527Y.getLineBaseline(0);
                        CharSequence charSequence = bVar.f3533c0;
                        float f11 = lineBaseline;
                        canvas.drawText(charSequence, 0, charSequence.length(), 0.0f, f11, textPaint);
                        if (i3 >= 31) {
                            textPaint.setShadowLayer(bVar.f3510H, bVar.f3511I, bVar.f3512J, bVar.f3513K);
                        }
                        String strTrim = bVar.f3533c0.toString().trim();
                        if (strTrim.endsWith("…")) {
                            i2 = 0;
                            strTrim = strTrim.substring(0, strTrim.length() - 1);
                        } else {
                            i2 = 0;
                        }
                        String str = strTrim;
                        textPaint.setAlpha(alpha);
                        canvas.drawText(str, 0, Math.min(bVar.f3527Y.getLineEnd(i2), str.length()), 0.0f, f11, (Paint) textPaint);
                    }
                    canvas.restoreToCount(iSave);
                }
            }
        }
        if (this.f1880K == null || (gVar = this.f1879J) == null) {
            return;
        }
        gVar.draw(canvas);
        if (this.f1898d.isFocused()) {
            Rect bounds = this.f1880K.getBounds();
            Rect bounds2 = this.f1879J.getBounds();
            float f12 = bVar.b;
            int iCenterX = bounds2.centerX();
            bounds.left = p018l0.a.c(iCenterX, bounds2.left, f12);
            bounds.right = p018l0.a.c(iCenterX, bounds2.right, f12);
            this.f1880K.draw(canvas);
        }
    }

    /* JADX WARN: Code duplicated, block: B:16:0x002f  */
    @Override // android.view.ViewGroup, android.view.View
    public final void drawableStateChanged() {
        boolean z2;
        ColorStateList colorStateList;
        if (this.f1939z0) {
            return;
        }
        this.f1939z0 = true;
        super.drawableStateChanged();
        int[] drawableState = getDrawableState();
        b bVar = this.v0;
        if (bVar != null) {
            bVar.f3514L = drawableState;
            ColorStateList colorStateList2 = bVar.f3542k;
            if ((colorStateList2 == null || !colorStateList2.isStateful()) && ((colorStateList = bVar.f3541j) == null || !colorStateList.isStateful())) {
                z2 = false;
            } else {
                bVar.h(false);
                z2 = true;
            }
        } else {
            z2 = false;
        }
        if (this.f1898d != null) {
            WeakHashMap weakHashMap = J.f401a;
            u(isLaidOut() && isEnabled(), false);
        }
        r();
        x();
        if (z2) {
            invalidate();
        }
        this.f1939z0 = false;
    }

    public final boolean e() {
        return this.f1873C && !TextUtils.isEmpty(this.f1874D) && (this.F instanceof C0007h);
    }

    public final g f(boolean z2) {
        int i2 = 0;
        float dimensionPixelOffset = getResources().getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_shape_corner_size_small_component);
        float f = z2 ? dimensionPixelOffset : 0.0f;
        EditText editText = this.f1898d;
        float popupElevation = editText instanceof z ? ((z) editText).getPopupElevation() : getResources().getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.m3_comp_outlined_autocomplete_menu_container_elevation);
        int dimensionPixelOffset2 = getResources().getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_exposed_dropdown_menu_popup_vertical_padding);
        i iVar = new i();
        i iVar2 = new i();
        i iVar3 = new i();
        i iVar4 = new i();
        e eVar = new e(i2);
        e eVar2 = new e(i2);
        e eVar3 = new e(i2);
        e eVar4 = new e(i2);
        F0.a aVar = new F0.a(f);
        F0.a aVar2 = new F0.a(f);
        F0.a aVar3 = new F0.a(dimensionPixelOffset);
        F0.a aVar4 = new F0.a(dimensionPixelOffset);
        k kVar = new k();
        kVar.f134a = iVar;
        kVar.b = iVar2;
        kVar.f135c = iVar3;
        kVar.f136d = iVar4;
        kVar.f137e = aVar;
        kVar.f = aVar2;
        kVar.g = aVar4;
        kVar.f138h = aVar3;
        kVar.f139i = eVar;
        kVar.f140j = eVar2;
        kVar.f141k = eVar3;
        kVar.f142l = eVar4;
        EditText editText2 = this.f1898d;
        ColorStateList dropDownBackgroundTintList = editText2 instanceof z ? ((z) editText2).getDropDownBackgroundTintList() : null;
        Context context = getContext();
        if (dropDownBackgroundTintList == null) {
            Paint paint = g.f104w;
            TypedValue typedValueN0 = A.a.n0(context, com.fortid.cryptowallet.R.attr.colorSurface, g.class.getSimpleName());
            int i3 = typedValueN0.resourceId;
            dropDownBackgroundTintList = ColorStateList.valueOf(i3 != 0 ? context.getColor(i3) : typedValueN0.data);
        }
        g gVar = new g();
        gVar.i(context);
        gVar.l(dropDownBackgroundTintList);
        gVar.k(popupElevation);
        gVar.setShapeAppearanceModel(kVar);
        f fVar = gVar.f105a;
        if (fVar.g == null) {
            fVar.g = new Rect();
        }
        gVar.f105a.g.set(0, dimensionPixelOffset2, 0, dimensionPixelOffset2);
        gVar.invalidateSelf();
        return gVar;
    }

    public final int g(int i2, boolean z2) {
        int compoundPaddingLeft;
        if (z2 || getPrefixText() == null) {
            compoundPaddingLeft = (!z2 || getSuffixText() == null) ? this.f1898d.getCompoundPaddingLeft() : this.f1896c.c();
        } else {
            compoundPaddingLeft = this.b.a();
        }
        return compoundPaddingLeft + i2;
    }

    @Override // android.widget.LinearLayout, android.view.View
    public int getBaseline() {
        EditText editText = this.f1898d;
        if (editText == null) {
            return super.getBaseline();
        }
        return c() + getPaddingTop() + editText.getBaseline();
    }

    public g getBoxBackground() {
        int i2 = this.f1884O;
        if (i2 == 1 || i2 == 2) {
            return this.F;
        }
        throw new IllegalStateException();
    }

    public int getBoxBackgroundColor() {
        return this.f1890U;
    }

    public int getBoxBackgroundMode() {
        return this.f1884O;
    }

    public int getBoxCollapsedPaddingTop() {
        return this.f1885P;
    }

    public float getBoxCornerRadiusBottomEnd() {
        boolean zE = p044z0.k.e(this);
        RectF rectF = this.f1894a0;
        return zE ? this.f1881L.f138h.a(rectF) : this.f1881L.g.a(rectF);
    }

    public float getBoxCornerRadiusBottomStart() {
        boolean zE = p044z0.k.e(this);
        RectF rectF = this.f1894a0;
        return zE ? this.f1881L.g.a(rectF) : this.f1881L.f138h.a(rectF);
    }

    public float getBoxCornerRadiusTopEnd() {
        boolean zE = p044z0.k.e(this);
        RectF rectF = this.f1894a0;
        return zE ? this.f1881L.f137e.a(rectF) : this.f1881L.f.a(rectF);
    }

    public float getBoxCornerRadiusTopStart() {
        boolean zE = p044z0.k.e(this);
        RectF rectF = this.f1894a0;
        return zE ? this.f1881L.f.a(rectF) : this.f1881L.f137e.a(rectF);
    }

    public int getBoxStrokeColor() {
        return this.f1914m0;
    }

    public ColorStateList getBoxStrokeErrorColor() {
        return this.f1916n0;
    }

    public int getBoxStrokeWidth() {
        return this.f1887R;
    }

    public int getBoxStrokeWidthFocused() {
        return this.f1888S;
    }

    public int getCounterMaxLength() {
        return this.f1911l;
    }

    public CharSequence getCounterOverflowDescription() {
        C0117c0 c0117c0;
        if (this.f1909k && this.f1913m && (c0117c0 = this.f1917o) != null) {
            return c0117c0.getContentDescription();
        }
        return null;
    }

    public ColorStateList getCounterOverflowTextColor() {
        return this.f1938z;
    }

    public ColorStateList getCounterTextColor() {
        return this.f1936y;
    }

    public ColorStateList getCursorColor() {
        return this.f1870A;
    }

    public ColorStateList getCursorErrorColor() {
        return this.f1871B;
    }

    public ColorStateList getDefaultHintTextColor() {
        return this.f1906i0;
    }

    public EditText getEditText() {
        return this.f1898d;
    }

    public CharSequence getEndIconContentDescription() {
        return this.f1896c.g.getContentDescription();
    }

    public Drawable getEndIconDrawable() {
        return this.f1896c.g.getDrawable();
    }

    public int getEndIconMinSize() {
        return this.f1896c.f341m;
    }

    public int getEndIconMode() {
        return this.f1896c.f337i;
    }

    public ImageView.ScaleType getEndIconScaleType() {
        return this.f1896c.f342n;
    }

    public CheckableImageButton getEndIconView() {
        return this.f1896c.g;
    }

    public CharSequence getError() {
        w wVar = this.f1907j;
        if (wVar.f374q) {
            return wVar.f373p;
        }
        return null;
    }

    public int getErrorAccessibilityLiveRegion() {
        return this.f1907j.f377t;
    }

    public CharSequence getErrorContentDescription() {
        return this.f1907j.f376s;
    }

    public int getErrorCurrentTextColors() {
        C0117c0 c0117c0 = this.f1907j.f375r;
        if (c0117c0 != null) {
            return c0117c0.getCurrentTextColor();
        }
        return -1;
    }

    public Drawable getErrorIconDrawable() {
        return this.f1896c.f333c.getDrawable();
    }

    public CharSequence getHelperText() {
        w wVar = this.f1907j;
        if (wVar.f381x) {
            return wVar.f380w;
        }
        return null;
    }

    public int getHelperTextCurrentTextColor() {
        C0117c0 c0117c0 = this.f1907j.f382y;
        if (c0117c0 != null) {
            return c0117c0.getCurrentTextColor();
        }
        return -1;
    }

    public CharSequence getHint() {
        if (this.f1873C) {
            return this.f1874D;
        }
        return null;
    }

    public final float getHintCollapsedTextHeight() {
        return this.v0.d();
    }

    public final int getHintCurrentCollapsedTextColor() {
        b bVar = this.v0;
        return bVar.e(bVar.f3542k);
    }

    public ColorStateList getHintTextColor() {
        return this.f1908j0;
    }

    public H getLengthCounter() {
        return this.f1915n;
    }

    public int getMaxEms() {
        return this.g;
    }

    public int getMaxWidth() {
        return this.f1905i;
    }

    public int getMinEms() {
        return this.f;
    }

    public int getMinWidth() {
        return this.f1903h;
    }

    @Deprecated
    public CharSequence getPasswordVisibilityToggleContentDescription() {
        return this.f1896c.g.getContentDescription();
    }

    @Deprecated
    public Drawable getPasswordVisibilityToggleDrawable() {
        return this.f1896c.g.getDrawable();
    }

    public CharSequence getPlaceholderText() {
        if (this.f1925s) {
            return this.f1923r;
        }
        return null;
    }

    public int getPlaceholderTextAppearance() {
        return this.f1931v;
    }

    public ColorStateList getPlaceholderTextColor() {
        return this.f1929u;
    }

    public CharSequence getPrefixText() {
        return this.b.f281c;
    }

    public ColorStateList getPrefixTextColor() {
        return this.b.b.getTextColors();
    }

    public TextView getPrefixTextView() {
        return this.b.b;
    }

    public k getShapeAppearanceModel() {
        return this.f1881L;
    }

    public CharSequence getStartIconContentDescription() {
        return this.b.f282d.getContentDescription();
    }

    public Drawable getStartIconDrawable() {
        return this.b.f282d.getDrawable();
    }

    public int getStartIconMinSize() {
        return this.b.g;
    }

    public ImageView.ScaleType getStartIconScaleType() {
        return this.b.f284h;
    }

    public CharSequence getSuffixText() {
        return this.f1896c.f344p;
    }

    public ColorStateList getSuffixTextColor() {
        return this.f1896c.f345q.getTextColors();
    }

    public TextView getSuffixTextView() {
        return this.f1896c.f345q;
    }

    public Typeface getTypeface() {
        return this.f1895b0;
    }

    public final int h(int i2, boolean z2) {
        int compoundPaddingRight;
        if (z2 || getSuffixText() == null) {
            compoundPaddingRight = (!z2 || getPrefixText() == null) ? this.f1898d.getCompoundPaddingRight() : this.b.a();
        } else {
            compoundPaddingRight = this.f1896c.c();
        }
        return i2 - compoundPaddingRight;
    }

    public final void i() {
        int i2 = this.f1884O;
        if (i2 == 0) {
            this.F = null;
            this.f1879J = null;
            this.f1880K = null;
        } else if (i2 == 1) {
            this.F = new g(this.f1881L);
            this.f1879J = new g();
            this.f1880K = new g();
        } else {
            if (i2 != 2) {
                throw new IllegalArgumentException(this.f1884O + " is illegal; only @BoxBackgroundMode constants are supported.");
            }
            if (!this.f1873C || (this.F instanceof C0007h)) {
                this.F = new g(this.f1881L);
            } else {
                k kVar = this.f1881L;
                int i3 = C0007h.f307y;
                if (kVar == null) {
                    kVar = new k();
                }
                C0006g c0006g = new C0006g(kVar, new RectF());
                C0007h c0007h = new C0007h(c0006g);
                c0007h.f308x = c0006g;
                this.F = c0007h;
            }
            this.f1879J = null;
            this.f1880K = null;
        }
        s();
        x();
        if (this.f1884O == 1) {
            if (getContext().getResources().getConfiguration().fontScale >= 2.0f) {
                this.f1885P = getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_font_2_0_box_collapsed_padding_top);
            } else if (A.a.X(getContext())) {
                this.f1885P = getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_font_1_3_box_collapsed_padding_top);
            }
        }
        if (this.f1898d != null && this.f1884O == 1) {
            if (getContext().getResources().getConfiguration().fontScale >= 2.0f) {
                EditText editText = this.f1898d;
                WeakHashMap weakHashMap = J.f401a;
                editText.setPaddingRelative(editText.getPaddingStart(), getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_filled_edittext_font_2_0_padding_top), this.f1898d.getPaddingEnd(), getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_filled_edittext_font_2_0_padding_bottom));
            } else if (A.a.X(getContext())) {
                EditText editText2 = this.f1898d;
                WeakHashMap weakHashMap2 = J.f401a;
                editText2.setPaddingRelative(editText2.getPaddingStart(), getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_filled_edittext_font_1_3_padding_top), this.f1898d.getPaddingEnd(), getResources().getDimensionPixelSize(com.fortid.cryptowallet.R.dimen.material_filled_edittext_font_1_3_padding_bottom));
            }
        }
        if (this.f1884O != 0) {
            t();
        }
        EditText editText3 = this.f1898d;
        if (editText3 instanceof AutoCompleteTextView) {
            AutoCompleteTextView autoCompleteTextView = (AutoCompleteTextView) editText3;
            if (autoCompleteTextView.getDropDownBackground() == null) {
                int i4 = this.f1884O;
                if (i4 == 2) {
                    autoCompleteTextView.setDropDownBackgroundDrawable(getOrCreateOutlinedDropDownMenuBackground());
                } else if (i4 == 1) {
                    autoCompleteTextView.setDropDownBackgroundDrawable(getOrCreateFilledDropDownMenuBackground());
                }
            }
        }
    }

    /* JADX WARN: Code duplicated, block: B:43:0x008d  */
    public final void j() {
        float f;
        float f2;
        float f3;
        RectF rectF;
        float f4;
        int i2;
        int i3;
        if (e()) {
            int width = this.f1898d.getWidth();
            int gravity = this.f1898d.getGravity();
            b bVar = this.v0;
            boolean zB = bVar.b(bVar.f3504A);
            bVar.f3506C = zB;
            Rect rect = bVar.f3534d;
            if (gravity != 17 && (gravity & 7) != 1) {
                if ((gravity & 8388613) == 8388613 || (gravity & 5) == 5) {
                    if (zB) {
                        i3 = rect.left;
                        f3 = i3;
                    } else {
                        f = rect.right;
                        f2 = bVar.f3528Z;
                    }
                } else if (zB) {
                    f = rect.right;
                    f2 = bVar.f3528Z;
                } else {
                    i3 = rect.left;
                    f3 = i3;
                }
                float fMax = Math.max(f3, rect.left);
                rectF = this.f1894a0;
                rectF.left = fMax;
                rectF.top = rect.top;
                if (gravity != 17 || (gravity & 7) == 1) {
                    f4 = (width / 2.0f) + (bVar.f3528Z / 2.0f);
                } else if ((gravity & 8388613) == 8388613 || (gravity & 5) == 5) {
                    if (bVar.f3506C) {
                        f4 = fMax + bVar.f3528Z;
                    } else {
                        i2 = rect.right;
                        f4 = i2;
                    }
                } else if (bVar.f3506C) {
                    i2 = rect.right;
                    f4 = i2;
                } else {
                    f4 = bVar.f3528Z + fMax;
                }
                rectF.right = Math.min(f4, rect.right);
                rectF.bottom = bVar.d() + rect.top;
                if (rectF.width() > 0.0f || rectF.height() <= 0.0f) {
                }
                float f5 = rectF.left;
                float f6 = this.f1883N;
                rectF.left = f5 - f6;
                rectF.right += f6;
                rectF.offset(-getPaddingLeft(), ((-getPaddingTop()) - (rectF.height() / 2.0f)) + this.f1886Q);
                C0007h c0007h = (C0007h) this.F;
                c0007h.getClass();
                c0007h.r(rectF.left, rectF.top, rectF.right, rectF.bottom);
                return;
            }
            f = width / 2.0f;
            f2 = bVar.f3528Z / 2.0f;
            f3 = f - f2;
            float fMax2 = Math.max(f3, rect.left);
            rectF = this.f1894a0;
            rectF.left = fMax2;
            rectF.top = rect.top;
            if (gravity != 17) {
                f4 = (width / 2.0f) + (bVar.f3528Z / 2.0f);
            } else {
                f4 = (width / 2.0f) + (bVar.f3528Z / 2.0f);
            }
            rectF.right = Math.min(f4, rect.right);
            rectF.bottom = bVar.d() + rect.top;
            if (rectF.width() > 0.0f) {
            }
        }
    }

    public final void l(C0117c0 c0117c0, int i2) {
        try {
            c0117c0.setTextAppearance(i2);
            if (c0117c0.getTextColors().getDefaultColor() != -65281) {
                return;
            }
        } catch (Exception unused) {
        }
        c0117c0.setTextAppearance(com.fortid.cryptowallet.R.style.TextAppearance_AppCompat_Caption);
        c0117c0.setTextColor(getContext().getColor(com.fortid.cryptowallet.R.color.design_error));
    }

    public final boolean m() {
        w wVar = this.f1907j;
        return (wVar.f372o != 1 || wVar.f375r == null || TextUtils.isEmpty(wVar.f373p)) ? false : true;
    }

    public final void n(Editable editable) {
        ((C) this.f1915n).getClass();
        int length = editable != null ? editable.length() : 0;
        boolean z2 = this.f1913m;
        int i2 = this.f1911l;
        String string = null;
        if (i2 == -1) {
            this.f1917o.setText(String.valueOf(length));
            this.f1917o.setContentDescription(null);
            this.f1913m = false;
        } else {
            this.f1913m = length > i2;
            Context context = getContext();
            this.f1917o.setContentDescription(context.getString(this.f1913m ? com.fortid.cryptowallet.R.string.character_counter_overflowed_content_description : com.fortid.cryptowallet.R.string.character_counter_content_description, Integer.valueOf(length), Integer.valueOf(this.f1911l)));
            if (z2 != this.f1913m) {
                o();
            }
            String str = I.b.b;
            I.b bVar = TextUtils.getLayoutDirectionFromLocale(Locale.getDefault()) == 1 ? I.b.f269e : I.b.f268d;
            C0117c0 c0117c0 = this.f1917o;
            String string2 = getContext().getString(com.fortid.cryptowallet.R.string.character_counter_pattern, Integer.valueOf(length), Integer.valueOf(this.f1911l));
            if (string2 == null) {
                bVar.getClass();
            } else {
                bVar.getClass();
                I.f fVar = I.g.f276a;
                string = bVar.c(string2).toString();
            }
            c0117c0.setText(string);
        }
        if (this.f1898d == null || z2 == this.f1913m) {
            return;
        }
        u(false, false);
        x();
        r();
    }

    public final void o() {
        ColorStateList colorStateList;
        ColorStateList colorStateList2;
        C0117c0 c0117c0 = this.f1917o;
        if (c0117c0 != null) {
            l(c0117c0, this.f1913m ? this.f1919p : this.f1921q);
            if (!this.f1913m && (colorStateList2 = this.f1936y) != null) {
                this.f1917o.setTextColor(colorStateList2);
            }
            if (!this.f1913m || (colorStateList = this.f1938z) == null) {
                return;
            }
            this.f1917o.setTextColor(colorStateList);
        }
    }

    @Override // android.view.View
    public final void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        this.v0.g(configuration);
    }

    @Override // android.view.ViewTreeObserver.OnGlobalLayoutListener
    public final void onGlobalLayout() {
        int iMax;
        s sVar = this.f1896c;
        sVar.getViewTreeObserver().removeOnGlobalLayoutListener(this);
        boolean z2 = false;
        this.f1872B0 = false;
        if (this.f1898d != null && this.f1898d.getMeasuredHeight() < (iMax = Math.max(sVar.getMeasuredHeight(), this.b.getMeasuredHeight()))) {
            this.f1898d.setMinimumHeight(iMax);
            z2 = true;
        }
        boolean zQ = q();
        if (z2 || zQ) {
            this.f1898d.post(new G0.f(3, this));
        }
    }

    @Override // android.widget.LinearLayout, android.view.ViewGroup, android.view.View
    public final void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        EditText editText = this.f1898d;
        if (editText != null) {
            ThreadLocal threadLocal = p044z0.c.f3558a;
            int width = editText.getWidth();
            int height = editText.getHeight();
            Rect rect = this.f1891V;
            rect.set(0, 0, width, height);
            ThreadLocal threadLocal2 = p044z0.c.f3558a;
            Matrix matrix = (Matrix) threadLocal2.get();
            if (matrix == null) {
                matrix = new Matrix();
                threadLocal2.set(matrix);
            } else {
                matrix.reset();
            }
            p044z0.c.a(this, editText, matrix);
            ThreadLocal threadLocal3 = p044z0.c.b;
            RectF rectF = (RectF) threadLocal3.get();
            if (rectF == null) {
                rectF = new RectF();
                threadLocal3.set(rectF);
            }
            rectF.set(rect);
            matrix.mapRect(rectF);
            rect.set((int) (rectF.left + 0.5f), (int) (rectF.top + 0.5f), (int) (rectF.right + 0.5f), (int) (rectF.bottom + 0.5f));
            g gVar = this.f1879J;
            if (gVar != null) {
                int i6 = rect.bottom;
                gVar.setBounds(rect.left, i6 - this.f1887R, rect.right, i6);
            }
            g gVar2 = this.f1880K;
            if (gVar2 != null) {
                int i7 = rect.bottom;
                gVar2.setBounds(rect.left, i7 - this.f1888S, rect.right, i7);
            }
            if (this.f1873C) {
                float textSize = this.f1898d.getTextSize();
                b bVar = this.v0;
                if (bVar.f3539h != textSize) {
                    bVar.f3539h = textSize;
                    bVar.h(false);
                }
                int gravity = this.f1898d.getGravity();
                int i8 = (gravity & (-113)) | 48;
                if (bVar.g != i8) {
                    bVar.g = i8;
                    bVar.h(false);
                }
                if (bVar.f != gravity) {
                    bVar.f = gravity;
                    bVar.h(false);
                }
                if (this.f1898d == null) {
                    throw new IllegalStateException();
                }
                boolean zE = p044z0.k.e(this);
                int i9 = rect.bottom;
                Rect rect2 = this.f1892W;
                rect2.bottom = i9;
                int i10 = this.f1884O;
                if (i10 == 1) {
                    rect2.left = g(rect.left, zE);
                    rect2.top = rect.top + this.f1885P;
                    rect2.right = h(rect.right, zE);
                } else if (i10 != 2) {
                    rect2.left = g(rect.left, zE);
                    rect2.top = getPaddingTop();
                    rect2.right = h(rect.right, zE);
                } else {
                    rect2.left = this.f1898d.getPaddingLeft() + rect.left;
                    rect2.top = rect.top - c();
                    rect2.right = rect.right - this.f1898d.getPaddingRight();
                }
                int i11 = rect2.left;
                int i12 = rect2.top;
                int i13 = rect2.right;
                int i14 = rect2.bottom;
                Rect rect3 = bVar.f3534d;
                if (rect3.left != i11 || rect3.top != i12 || rect3.right != i13 || rect3.bottom != i14) {
                    rect3.set(i11, i12, i13, i14);
                    bVar.f3515M = true;
                }
                if (this.f1898d == null) {
                    throw new IllegalStateException();
                }
                TextPaint textPaint = bVar.f3517O;
                textPaint.setTextSize(bVar.f3539h);
                textPaint.setTypeface(bVar.f3552u);
                textPaint.setLetterSpacing(bVar.f3525W);
                float f = -textPaint.ascent();
                rect2.left = this.f1898d.getCompoundPaddingLeft() + rect.left;
                rect2.top = (this.f1884O != 1 || this.f1898d.getMinLines() > 1) ? rect.top + this.f1898d.getCompoundPaddingTop() : (int) (rect.centerY() - (f / 2.0f));
                rect2.right = rect.right - this.f1898d.getCompoundPaddingRight();
                int compoundPaddingBottom = (this.f1884O != 1 || this.f1898d.getMinLines() > 1) ? rect.bottom - this.f1898d.getCompoundPaddingBottom() : (int) (rect2.top + f);
                rect2.bottom = compoundPaddingBottom;
                int i15 = rect2.left;
                int i16 = rect2.top;
                int i17 = rect2.right;
                Rect rect4 = bVar.f3532c;
                if (rect4.left != i15 || rect4.top != i16 || rect4.right != i17 || rect4.bottom != compoundPaddingBottom) {
                    rect4.set(i15, i16, i17, compoundPaddingBottom);
                    bVar.f3515M = true;
                }
                bVar.h(false);
                if (!e() || this.f1930u0) {
                    return;
                }
                j();
            }
        }
    }

    @Override // android.widget.LinearLayout, android.view.View
    public final void onMeasure(int i2, int i3) {
        EditText editText;
        super.onMeasure(i2, i3);
        boolean z2 = this.f1872B0;
        s sVar = this.f1896c;
        if (!z2) {
            sVar.getViewTreeObserver().addOnGlobalLayoutListener(this);
            this.f1872B0 = true;
        }
        if (this.f1927t != null && (editText = this.f1898d) != null) {
            this.f1927t.setGravity(editText.getGravity());
            this.f1927t.setPadding(this.f1898d.getCompoundPaddingLeft(), this.f1898d.getCompoundPaddingTop(), this.f1898d.getCompoundPaddingRight(), this.f1898d.getCompoundPaddingBottom());
        }
        sVar.m();
    }

    @Override // android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        if (!(parcelable instanceof I)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        I i2 = (I) parcelable;
        super.onRestoreInstanceState(i2.g);
        setError(i2.f292i);
        if (i2.f293j) {
            post(new E(0, this));
        }
        requestLayout();
    }

    @Override // android.widget.LinearLayout, android.view.View
    public final void onRtlPropertiesChanged(int i2) {
        super.onRtlPropertiesChanged(i2);
        boolean z2 = i2 == 1;
        if (z2 != this.f1882M) {
            F0.c cVar = this.f1881L.f137e;
            RectF rectF = this.f1894a0;
            float fA = cVar.a(rectF);
            float fA2 = this.f1881L.f.a(rectF);
            float fA3 = this.f1881L.f138h.a(rectF);
            float fA4 = this.f1881L.g.a(rectF);
            k kVar = this.f1881L;
            A.a aVar = kVar.f134a;
            A.a aVar2 = kVar.b;
            A.a aVar3 = kVar.f136d;
            A.a aVar4 = kVar.f135c;
            e eVar = new e(0);
            e eVar2 = new e(0);
            e eVar3 = new e(0);
            e eVar4 = new e(0);
            j.b(aVar2);
            j.b(aVar);
            j.b(aVar4);
            j.b(aVar3);
            F0.a aVar5 = new F0.a(fA2);
            F0.a aVar6 = new F0.a(fA);
            F0.a aVar7 = new F0.a(fA4);
            F0.a aVar8 = new F0.a(fA3);
            k kVar2 = new k();
            kVar2.f134a = aVar2;
            kVar2.b = aVar;
            kVar2.f135c = aVar3;
            kVar2.f136d = aVar4;
            kVar2.f137e = aVar5;
            kVar2.f = aVar6;
            kVar2.g = aVar8;
            kVar2.f138h = aVar7;
            kVar2.f139i = eVar;
            kVar2.f140j = eVar2;
            kVar2.f141k = eVar3;
            kVar2.f142l = eVar4;
            this.f1882M = z2;
            setShapeAppearanceModel(kVar2);
        }
    }

    @Override // android.view.View
    public final Parcelable onSaveInstanceState() {
        I i2 = new I(super.onSaveInstanceState());
        if (m()) {
            i2.f292i = getError();
        }
        s sVar = this.f1896c;
        i2.f293j = sVar.f337i != 0 && sVar.g.f1831d;
        return i2;
    }

    /* JADX WARN: Code duplicated, block: B:7:0x0013  */
    public final void p() {
        ColorStateList colorStateList;
        ColorStateList colorStateListValueOf = this.f1870A;
        if (colorStateListValueOf == null) {
            Context context = getContext();
            TypedValue typedValueJ0 = A.a.j0(context, com.fortid.cryptowallet.R.attr.colorControlActivated);
            if (typedValueJ0 != null) {
                int i2 = typedValueJ0.resourceId;
                if (i2 != 0) {
                    colorStateListValueOf = A.a.D(context, i2);
                } else {
                    int i3 = typedValueJ0.data;
                    if (i3 != 0) {
                        colorStateListValueOf = ColorStateList.valueOf(i3);
                    } else {
                        colorStateListValueOf = null;
                    }
                }
            } else {
                colorStateListValueOf = null;
            }
        }
        EditText editText = this.f1898d;
        if (editText == null || editText.getTextCursorDrawable() == null) {
            return;
        }
        Drawable drawableMutate = this.f1898d.getTextCursorDrawable().mutate();
        if ((m() || (this.f1917o != null && this.f1913m)) && (colorStateList = this.f1871B) != null) {
            colorStateListValueOf = colorStateList;
        }
        drawableMutate.setTintList(colorStateListValueOf);
    }

    /* JADX WARN: Code duplicated, block: B:21:0x005f  */
    /* JADX WARN: Code duplicated, block: B:23:0x0063  */
    /* JADX WARN: Code duplicated, block: B:25:0x0078  */
    public final boolean q() {
        boolean z2;
        if (this.f1898d == null) {
            return false;
        }
        CheckableImageButton checkableImageButton = null;
        boolean z3 = true;
        if (getStartIconDrawable() != null || (getPrefixText() != null && getPrefixTextView().getVisibility() == 0)) {
            B b = this.b;
            if (b.getMeasuredWidth() > 0) {
                int measuredWidth = b.getMeasuredWidth() - this.f1898d.getPaddingLeft();
                if (this.f1897c0 == null || this.f1899d0 != measuredWidth) {
                    ColorDrawable colorDrawable = new ColorDrawable();
                    this.f1897c0 = colorDrawable;
                    this.f1899d0 = measuredWidth;
                    colorDrawable.setBounds(0, 0, measuredWidth, 1);
                }
                Drawable[] compoundDrawablesRelative = this.f1898d.getCompoundDrawablesRelative();
                Drawable drawable = compoundDrawablesRelative[0];
                ColorDrawable colorDrawable2 = this.f1897c0;
                if (drawable != colorDrawable2) {
                    this.f1898d.setCompoundDrawablesRelative(colorDrawable2, compoundDrawablesRelative[1], compoundDrawablesRelative[2], compoundDrawablesRelative[3]);
                    z2 = true;
                } else {
                    z2 = false;
                }
            } else if (this.f1897c0 != null) {
                Drawable[] compoundDrawablesRelative2 = this.f1898d.getCompoundDrawablesRelative();
                this.f1898d.setCompoundDrawablesRelative(null, compoundDrawablesRelative2[1], compoundDrawablesRelative2[2], compoundDrawablesRelative2[3]);
                this.f1897c0 = null;
                z2 = true;
            } else {
                z2 = false;
            }
        } else if (this.f1897c0 != null) {
            Drawable[] compoundDrawablesRelative3 = this.f1898d.getCompoundDrawablesRelative();
            this.f1898d.setCompoundDrawablesRelative(null, compoundDrawablesRelative3[1], compoundDrawablesRelative3[2], compoundDrawablesRelative3[3]);
            this.f1897c0 = null;
            z2 = true;
        } else {
            z2 = false;
        }
        s sVar = this.f1896c;
        if ((sVar.e() || ((sVar.f337i != 0 && sVar.d()) || sVar.f344p != null)) && sVar.getMeasuredWidth() > 0) {
            int measuredWidth2 = sVar.f345q.getMeasuredWidth() - this.f1898d.getPaddingRight();
            if (sVar.e()) {
                checkableImageButton = sVar.f333c;
            } else if (sVar.f337i != 0 && sVar.d()) {
                checkableImageButton = sVar.g;
            }
            if (checkableImageButton != null) {
                measuredWidth2 = ((ViewGroup.MarginLayoutParams) checkableImageButton.getLayoutParams()).getMarginStart() + checkableImageButton.getMeasuredWidth() + measuredWidth2;
            }
            Drawable[] compoundDrawablesRelative4 = this.f1898d.getCompoundDrawablesRelative();
            ColorDrawable colorDrawable3 = this.f1902f0;
            if (colorDrawable3 == null || this.g0 == measuredWidth2) {
                if (colorDrawable3 == null) {
                    ColorDrawable colorDrawable4 = new ColorDrawable();
                    this.f1902f0 = colorDrawable4;
                    this.g0 = measuredWidth2;
                    colorDrawable4.setBounds(0, 0, measuredWidth2, 1);
                }
                Drawable drawable2 = compoundDrawablesRelative4[2];
                ColorDrawable colorDrawable5 = this.f1902f0;
                if (drawable2 != colorDrawable5) {
                    this.f1904h0 = drawable2;
                    this.f1898d.setCompoundDrawablesRelative(compoundDrawablesRelative4[0], compoundDrawablesRelative4[1], colorDrawable5, compoundDrawablesRelative4[3]);
                } else {
                    z3 = z2;
                }
            } else {
                this.g0 = measuredWidth2;
                colorDrawable3.setBounds(0, 0, measuredWidth2, 1);
                this.f1898d.setCompoundDrawablesRelative(compoundDrawablesRelative4[0], compoundDrawablesRelative4[1], this.f1902f0, compoundDrawablesRelative4[3]);
            }
        } else {
            if (this.f1902f0 == null) {
                return z2;
            }
            Drawable[] compoundDrawablesRelative5 = this.f1898d.getCompoundDrawablesRelative();
            if (compoundDrawablesRelative5[2] == this.f1902f0) {
                this.f1898d.setCompoundDrawablesRelative(compoundDrawablesRelative5[0], compoundDrawablesRelative5[1], this.f1904h0, compoundDrawablesRelative5[3]);
            } else {
                z3 = z2;
            }
            this.f1902f0 = null;
        }
        return z3;
    }

    public final void r() {
        Drawable background;
        C0117c0 c0117c0;
        EditText editText = this.f1898d;
        if (editText == null || this.f1884O != 0 || (background = editText.getBackground()) == null) {
            return;
        }
        int[] iArr = AbstractC0137m0.f2759a;
        Drawable drawableMutate = background.mutate();
        if (m()) {
            drawableMutate.setColorFilter(C0151u.c(getErrorCurrentTextColors(), PorterDuff.Mode.SRC_IN));
        } else if (this.f1913m && (c0117c0 = this.f1917o) != null) {
            drawableMutate.setColorFilter(C0151u.c(c0117c0.getCurrentTextColor(), PorterDuff.Mode.SRC_IN));
        } else {
            drawableMutate.clearColorFilter();
            this.f1898d.refreshDrawableState();
        }
    }

    public final void s() {
        EditText editText = this.f1898d;
        if (editText == null || this.F == null) {
            return;
        }
        if ((this.f1878I || editText.getBackground() == null) && this.f1884O != 0) {
            Drawable editTextBoxBackground = getEditTextBoxBackground();
            EditText editText2 = this.f1898d;
            WeakHashMap weakHashMap = J.f401a;
            editText2.setBackground(editTextBoxBackground);
            this.f1878I = true;
        }
    }

    public void setBoxBackgroundColor(int i2) {
        if (this.f1890U != i2) {
            this.f1890U = i2;
            this.f1918o0 = i2;
            this.f1922q0 = i2;
            this.f1924r0 = i2;
            b();
        }
    }

    public void setBoxBackgroundColorResource(int i2) {
        setBoxBackgroundColor(getContext().getColor(i2));
    }

    public void setBoxBackgroundColorStateList(ColorStateList colorStateList) {
        int defaultColor = colorStateList.getDefaultColor();
        this.f1918o0 = defaultColor;
        this.f1890U = defaultColor;
        this.f1920p0 = colorStateList.getColorForState(new int[]{-16842910}, -1);
        this.f1922q0 = colorStateList.getColorForState(new int[]{R.attr.state_focused, R.attr.state_enabled}, -1);
        this.f1924r0 = colorStateList.getColorForState(new int[]{R.attr.state_hovered, R.attr.state_enabled}, -1);
        b();
    }

    public void setBoxBackgroundMode(int i2) {
        if (i2 == this.f1884O) {
            return;
        }
        this.f1884O = i2;
        if (this.f1898d != null) {
            i();
        }
    }

    public void setBoxCollapsedPaddingTop(int i2) {
        this.f1885P = i2;
    }

    public void setBoxCornerFamily(int i2) {
        j jVarE = this.f1881L.e();
        F0.c cVar = this.f1881L.f137e;
        A.a aVarT = A.a.t(i2);
        jVarE.f125a = aVarT;
        j.b(aVarT);
        jVarE.f128e = cVar;
        F0.c cVar2 = this.f1881L.f;
        A.a aVarT2 = A.a.t(i2);
        jVarE.b = aVarT2;
        j.b(aVarT2);
        jVarE.f = cVar2;
        F0.c cVar3 = this.f1881L.f138h;
        A.a aVarT3 = A.a.t(i2);
        jVarE.f127d = aVarT3;
        j.b(aVarT3);
        jVarE.f129h = cVar3;
        F0.c cVar4 = this.f1881L.g;
        A.a aVarT4 = A.a.t(i2);
        jVarE.f126c = aVarT4;
        j.b(aVarT4);
        jVarE.g = cVar4;
        this.f1881L = jVarE.a();
        b();
    }

    public void setBoxStrokeColor(int i2) {
        if (this.f1914m0 != i2) {
            this.f1914m0 = i2;
            x();
        }
    }

    public void setBoxStrokeColorStateList(ColorStateList colorStateList) {
        if (colorStateList.isStateful()) {
            this.f1910k0 = colorStateList.getDefaultColor();
            this.f1926s0 = colorStateList.getColorForState(new int[]{-16842910}, -1);
            this.f1912l0 = colorStateList.getColorForState(new int[]{R.attr.state_hovered, R.attr.state_enabled}, -1);
            this.f1914m0 = colorStateList.getColorForState(new int[]{R.attr.state_focused, R.attr.state_enabled}, -1);
        } else if (this.f1914m0 != colorStateList.getDefaultColor()) {
            this.f1914m0 = colorStateList.getDefaultColor();
        }
        x();
    }

    public void setBoxStrokeErrorColor(ColorStateList colorStateList) {
        if (this.f1916n0 != colorStateList) {
            this.f1916n0 = colorStateList;
            x();
        }
    }

    public void setBoxStrokeWidth(int i2) {
        this.f1887R = i2;
        x();
    }

    public void setBoxStrokeWidthFocused(int i2) {
        this.f1888S = i2;
        x();
    }

    public void setBoxStrokeWidthFocusedResource(int i2) {
        setBoxStrokeWidthFocused(getResources().getDimensionPixelSize(i2));
    }

    public void setBoxStrokeWidthResource(int i2) {
        setBoxStrokeWidth(getResources().getDimensionPixelSize(i2));
    }

    public void setCounterEnabled(boolean z2) {
        if (this.f1909k != z2) {
            w wVar = this.f1907j;
            if (z2) {
                C0117c0 c0117c0 = new C0117c0(getContext(), null);
                this.f1917o = c0117c0;
                c0117c0.setId(com.fortid.cryptowallet.R.id.textinput_counter);
                Typeface typeface = this.f1895b0;
                if (typeface != null) {
                    this.f1917o.setTypeface(typeface);
                }
                this.f1917o.setMaxLines(1);
                wVar.a(this.f1917o, 2);
                ((ViewGroup.MarginLayoutParams) this.f1917o.getLayoutParams()).setMarginStart(getResources().getDimensionPixelOffset(com.fortid.cryptowallet.R.dimen.mtrl_textinput_counter_margin_start));
                o();
                if (this.f1917o != null) {
                    EditText editText = this.f1898d;
                    n(editText != null ? editText.getText() : null);
                }
            } else {
                wVar.g(this.f1917o, 2);
                this.f1917o = null;
            }
            this.f1909k = z2;
        }
    }

    public void setCounterMaxLength(int i2) {
        if (this.f1911l != i2) {
            if (i2 > 0) {
                this.f1911l = i2;
            } else {
                this.f1911l = -1;
            }
            if (!this.f1909k || this.f1917o == null) {
                return;
            }
            EditText editText = this.f1898d;
            n(editText == null ? null : editText.getText());
        }
    }

    public void setCounterOverflowTextAppearance(int i2) {
        if (this.f1919p != i2) {
            this.f1919p = i2;
            o();
        }
    }

    public void setCounterOverflowTextColor(ColorStateList colorStateList) {
        if (this.f1938z != colorStateList) {
            this.f1938z = colorStateList;
            o();
        }
    }

    public void setCounterTextAppearance(int i2) {
        if (this.f1921q != i2) {
            this.f1921q = i2;
            o();
        }
    }

    public void setCounterTextColor(ColorStateList colorStateList) {
        if (this.f1936y != colorStateList) {
            this.f1936y = colorStateList;
            o();
        }
    }

    public void setCursorColor(ColorStateList colorStateList) {
        if (this.f1870A != colorStateList) {
            this.f1870A = colorStateList;
            p();
        }
    }

    public void setCursorErrorColor(ColorStateList colorStateList) {
        if (this.f1871B != colorStateList) {
            this.f1871B = colorStateList;
            if (m() || (this.f1917o != null && this.f1913m)) {
                p();
            }
        }
    }

    public void setDefaultHintTextColor(ColorStateList colorStateList) {
        this.f1906i0 = colorStateList;
        this.f1908j0 = colorStateList;
        if (this.f1898d != null) {
            u(false, false);
        }
    }

    @Override // android.view.View
    public void setEnabled(boolean z2) {
        k(this, z2);
        super.setEnabled(z2);
    }

    public void setEndIconActivated(boolean z2) {
        this.f1896c.g.setActivated(z2);
    }

    public void setEndIconCheckable(boolean z2) {
        this.f1896c.g.setCheckable(z2);
    }

    public void setEndIconContentDescription(int i2) {
        s sVar = this.f1896c;
        CharSequence text = i2 != 0 ? sVar.getResources().getText(i2) : null;
        CheckableImageButton checkableImageButton = sVar.g;
        if (checkableImageButton.getContentDescription() != text) {
            checkableImageButton.setContentDescription(text);
        }
    }

    public void setEndIconDrawable(int i2) {
        s sVar = this.f1896c;
        Drawable drawableS = i2 != 0 ? P.e.s(sVar.getContext(), i2) : null;
        CheckableImageButton checkableImageButton = sVar.g;
        checkableImageButton.setImageDrawable(drawableS);
        if (drawableS != null) {
            ColorStateList colorStateList = sVar.f339k;
            PorterDuff.Mode mode = sVar.f340l;
            TextInputLayout textInputLayout = sVar.f332a;
            A.a.d(textInputLayout, checkableImageButton, colorStateList, mode);
            A.a.i0(textInputLayout, checkableImageButton, sVar.f339k);
        }
    }

    public void setEndIconMinSize(int i2) {
        s sVar = this.f1896c;
        if (i2 < 0) {
            sVar.getClass();
            throw new IllegalArgumentException("endIconSize cannot be less than 0");
        }
        if (i2 != sVar.f341m) {
            sVar.f341m = i2;
            CheckableImageButton checkableImageButton = sVar.g;
            checkableImageButton.setMinimumWidth(i2);
            checkableImageButton.setMinimumHeight(i2);
            CheckableImageButton checkableImageButton2 = sVar.f333c;
            checkableImageButton2.setMinimumWidth(i2);
            checkableImageButton2.setMinimumHeight(i2);
        }
    }

    public void setEndIconMode(int i2) {
        this.f1896c.g(i2);
    }

    public void setEndIconOnClickListener(View.OnClickListener onClickListener) {
        s sVar = this.f1896c;
        View.OnLongClickListener onLongClickListener = sVar.f343o;
        CheckableImageButton checkableImageButton = sVar.g;
        checkableImageButton.setOnClickListener(onClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setEndIconOnLongClickListener(View.OnLongClickListener onLongClickListener) {
        s sVar = this.f1896c;
        sVar.f343o = onLongClickListener;
        CheckableImageButton checkableImageButton = sVar.g;
        checkableImageButton.setOnLongClickListener(onLongClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setEndIconScaleType(ImageView.ScaleType scaleType) {
        s sVar = this.f1896c;
        sVar.f342n = scaleType;
        sVar.g.setScaleType(scaleType);
        sVar.f333c.setScaleType(scaleType);
    }

    public void setEndIconTintList(ColorStateList colorStateList) {
        s sVar = this.f1896c;
        if (sVar.f339k != colorStateList) {
            sVar.f339k = colorStateList;
            A.a.d(sVar.f332a, sVar.g, colorStateList, sVar.f340l);
        }
    }

    public void setEndIconTintMode(PorterDuff.Mode mode) {
        s sVar = this.f1896c;
        if (sVar.f340l != mode) {
            sVar.f340l = mode;
            A.a.d(sVar.f332a, sVar.g, sVar.f339k, mode);
        }
    }

    public void setEndIconVisible(boolean z2) {
        this.f1896c.h(z2);
    }

    public void setError(CharSequence charSequence) {
        w wVar = this.f1907j;
        if (!wVar.f374q) {
            if (TextUtils.isEmpty(charSequence)) {
                return;
            } else {
                setErrorEnabled(true);
            }
        }
        if (TextUtils.isEmpty(charSequence)) {
            wVar.f();
            return;
        }
        wVar.c();
        wVar.f373p = charSequence;
        wVar.f375r.setText(charSequence);
        int i2 = wVar.f371n;
        if (i2 != 1) {
            wVar.f372o = 1;
        }
        wVar.i(i2, wVar.f372o, wVar.h(wVar.f375r, charSequence));
    }

    public void setErrorAccessibilityLiveRegion(int i2) {
        w wVar = this.f1907j;
        wVar.f377t = i2;
        C0117c0 c0117c0 = wVar.f375r;
        if (c0117c0 != null) {
            WeakHashMap weakHashMap = J.f401a;
            c0117c0.setAccessibilityLiveRegion(i2);
        }
    }

    public void setErrorContentDescription(CharSequence charSequence) {
        w wVar = this.f1907j;
        wVar.f376s = charSequence;
        C0117c0 c0117c0 = wVar.f375r;
        if (c0117c0 != null) {
            c0117c0.setContentDescription(charSequence);
        }
    }

    public void setErrorEnabled(boolean z2) {
        w wVar = this.f1907j;
        if (wVar.f374q == z2) {
            return;
        }
        wVar.c();
        TextInputLayout textInputLayout = wVar.f365h;
        if (z2) {
            C0117c0 c0117c0 = new C0117c0(wVar.g, null);
            wVar.f375r = c0117c0;
            c0117c0.setId(com.fortid.cryptowallet.R.id.textinput_error);
            wVar.f375r.setTextAlignment(5);
            Typeface typeface = wVar.f360B;
            if (typeface != null) {
                wVar.f375r.setTypeface(typeface);
            }
            int i2 = wVar.f378u;
            wVar.f378u = i2;
            C0117c0 c0117c1 = wVar.f375r;
            if (c0117c1 != null) {
                textInputLayout.l(c0117c1, i2);
            }
            ColorStateList colorStateList = wVar.f379v;
            wVar.f379v = colorStateList;
            C0117c0 c0117c2 = wVar.f375r;
            if (c0117c2 != null && colorStateList != null) {
                c0117c2.setTextColor(colorStateList);
            }
            CharSequence charSequence = wVar.f376s;
            wVar.f376s = charSequence;
            C0117c0 c0117c3 = wVar.f375r;
            if (c0117c3 != null) {
                c0117c3.setContentDescription(charSequence);
            }
            int i3 = wVar.f377t;
            wVar.f377t = i3;
            C0117c0 c0117c4 = wVar.f375r;
            if (c0117c4 != null) {
                WeakHashMap weakHashMap = J.f401a;
                c0117c4.setAccessibilityLiveRegion(i3);
            }
            wVar.f375r.setVisibility(4);
            wVar.a(wVar.f375r, 0);
        } else {
            wVar.f();
            wVar.g(wVar.f375r, 0);
            wVar.f375r = null;
            textInputLayout.r();
            textInputLayout.x();
        }
        wVar.f374q = z2;
    }

    public void setErrorIconDrawable(int i2) {
        s sVar = this.f1896c;
        sVar.i(i2 != 0 ? P.e.s(sVar.getContext(), i2) : null);
        A.a.i0(sVar.f332a, sVar.f333c, sVar.f334d);
    }

    public void setErrorIconOnClickListener(View.OnClickListener onClickListener) {
        s sVar = this.f1896c;
        CheckableImageButton checkableImageButton = sVar.f333c;
        View.OnLongClickListener onLongClickListener = sVar.f;
        checkableImageButton.setOnClickListener(onClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setErrorIconOnLongClickListener(View.OnLongClickListener onLongClickListener) {
        s sVar = this.f1896c;
        sVar.f = onLongClickListener;
        CheckableImageButton checkableImageButton = sVar.f333c;
        checkableImageButton.setOnLongClickListener(onLongClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setErrorIconTintList(ColorStateList colorStateList) {
        s sVar = this.f1896c;
        if (sVar.f334d != colorStateList) {
            sVar.f334d = colorStateList;
            A.a.d(sVar.f332a, sVar.f333c, colorStateList, sVar.f335e);
        }
    }

    public void setErrorIconTintMode(PorterDuff.Mode mode) {
        s sVar = this.f1896c;
        if (sVar.f335e != mode) {
            sVar.f335e = mode;
            A.a.d(sVar.f332a, sVar.f333c, sVar.f334d, mode);
        }
    }

    public void setErrorTextAppearance(int i2) {
        w wVar = this.f1907j;
        wVar.f378u = i2;
        C0117c0 c0117c0 = wVar.f375r;
        if (c0117c0 != null) {
            wVar.f365h.l(c0117c0, i2);
        }
    }

    public void setErrorTextColor(ColorStateList colorStateList) {
        w wVar = this.f1907j;
        wVar.f379v = colorStateList;
        C0117c0 c0117c0 = wVar.f375r;
        if (c0117c0 == null || colorStateList == null) {
            return;
        }
        c0117c0.setTextColor(colorStateList);
    }

    public void setExpandedHintEnabled(boolean z2) {
        if (this.f1933w0 != z2) {
            this.f1933w0 = z2;
            u(false, false);
        }
    }

    public void setHelperText(CharSequence charSequence) {
        boolean zIsEmpty = TextUtils.isEmpty(charSequence);
        w wVar = this.f1907j;
        if (zIsEmpty) {
            if (wVar.f381x) {
                setHelperTextEnabled(false);
                return;
            }
            return;
        }
        if (!wVar.f381x) {
            setHelperTextEnabled(true);
        }
        wVar.c();
        wVar.f380w = charSequence;
        wVar.f382y.setText(charSequence);
        int i2 = wVar.f371n;
        if (i2 != 2) {
            wVar.f372o = 2;
        }
        wVar.i(i2, wVar.f372o, wVar.h(wVar.f382y, charSequence));
    }

    public void setHelperTextColor(ColorStateList colorStateList) {
        w wVar = this.f1907j;
        wVar.f359A = colorStateList;
        C0117c0 c0117c0 = wVar.f382y;
        if (c0117c0 == null || colorStateList == null) {
            return;
        }
        c0117c0.setTextColor(colorStateList);
    }

    public void setHelperTextEnabled(boolean z2) {
        w wVar = this.f1907j;
        if (wVar.f381x == z2) {
            return;
        }
        wVar.c();
        if (z2) {
            C0117c0 c0117c0 = new C0117c0(wVar.g, null);
            wVar.f382y = c0117c0;
            c0117c0.setId(com.fortid.cryptowallet.R.id.textinput_helper_text);
            wVar.f382y.setTextAlignment(5);
            Typeface typeface = wVar.f360B;
            if (typeface != null) {
                wVar.f382y.setTypeface(typeface);
            }
            wVar.f382y.setVisibility(4);
            wVar.f382y.setAccessibilityLiveRegion(1);
            int i2 = wVar.f383z;
            wVar.f383z = i2;
            C0117c0 c0117c1 = wVar.f382y;
            if (c0117c1 != null) {
                c0117c1.setTextAppearance(i2);
            }
            ColorStateList colorStateList = wVar.f359A;
            wVar.f359A = colorStateList;
            C0117c0 c0117c2 = wVar.f382y;
            if (c0117c2 != null && colorStateList != null) {
                c0117c2.setTextColor(colorStateList);
            }
            wVar.a(wVar.f382y, 1);
            wVar.f382y.setAccessibilityDelegate(new v(wVar));
        } else {
            wVar.c();
            int i3 = wVar.f371n;
            if (i3 == 2) {
                wVar.f372o = 0;
            }
            wVar.i(i3, wVar.f372o, wVar.h(wVar.f382y, ""));
            wVar.g(wVar.f382y, 1);
            wVar.f382y = null;
            TextInputLayout textInputLayout = wVar.f365h;
            textInputLayout.r();
            textInputLayout.x();
        }
        wVar.f381x = z2;
    }

    public void setHelperTextTextAppearance(int i2) {
        w wVar = this.f1907j;
        wVar.f383z = i2;
        C0117c0 c0117c0 = wVar.f382y;
        if (c0117c0 != null) {
            c0117c0.setTextAppearance(i2);
        }
    }

    public void setHint(CharSequence charSequence) {
        if (this.f1873C) {
            setHintInternal(charSequence);
            sendAccessibilityEvent(2048);
        }
    }

    public void setHintAnimationEnabled(boolean z2) {
        this.f1935x0 = z2;
    }

    public void setHintEnabled(boolean z2) {
        if (z2 != this.f1873C) {
            this.f1873C = z2;
            if (z2) {
                CharSequence hint = this.f1898d.getHint();
                if (!TextUtils.isEmpty(hint)) {
                    if (TextUtils.isEmpty(this.f1874D)) {
                        setHint(hint);
                    }
                    this.f1898d.setHint((CharSequence) null);
                }
                this.f1875E = true;
            } else {
                this.f1875E = false;
                if (!TextUtils.isEmpty(this.f1874D) && TextUtils.isEmpty(this.f1898d.getHint())) {
                    this.f1898d.setHint(this.f1874D);
                }
                setHintInternal(null);
            }
            if (this.f1898d != null) {
                t();
            }
        }
    }

    public void setHintTextAppearance(int i2) {
        b bVar = this.v0;
        TextInputLayout textInputLayout = bVar.f3529a;
        d dVar = new d(textInputLayout.getContext(), i2);
        ColorStateList colorStateList = dVar.f73j;
        if (colorStateList != null) {
            bVar.f3542k = colorStateList;
        }
        float f = dVar.f74k;
        if (f != 0.0f) {
            bVar.f3540i = f;
        }
        ColorStateList colorStateList2 = dVar.f67a;
        if (colorStateList2 != null) {
            bVar.f3523U = colorStateList2;
        }
        bVar.f3521S = dVar.f70e;
        bVar.f3522T = dVar.f;
        bVar.f3520R = dVar.g;
        bVar.f3524V = dVar.f72i;
        C0.a aVar = bVar.f3556y;
        if (aVar != null) {
            aVar.g = true;
        }
        p025p.b bVar2 = new p025p.b(bVar);
        dVar.a();
        bVar.f3556y = new C0.a(bVar2, dVar.f77n);
        dVar.c(textInputLayout.getContext(), bVar.f3556y);
        bVar.h(false);
        this.f1908j0 = bVar.f3542k;
        if (this.f1898d != null) {
            u(false, false);
            t();
        }
    }

    public void setHintTextColor(ColorStateList colorStateList) {
        if (this.f1908j0 != colorStateList) {
            if (this.f1906i0 == null) {
                b bVar = this.v0;
                if (bVar.f3542k != colorStateList) {
                    bVar.f3542k = colorStateList;
                    bVar.h(false);
                }
            }
            this.f1908j0 = colorStateList;
            if (this.f1898d != null) {
                u(false, false);
            }
        }
    }

    public void setLengthCounter(H h2) {
        this.f1915n = h2;
    }

    public void setMaxEms(int i2) {
        this.g = i2;
        EditText editText = this.f1898d;
        if (editText == null || i2 == -1) {
            return;
        }
        editText.setMaxEms(i2);
    }

    public void setMaxWidth(int i2) {
        this.f1905i = i2;
        EditText editText = this.f1898d;
        if (editText == null || i2 == -1) {
            return;
        }
        editText.setMaxWidth(i2);
    }

    public void setMaxWidthResource(int i2) {
        setMaxWidth(getContext().getResources().getDimensionPixelSize(i2));
    }

    public void setMinEms(int i2) {
        this.f = i2;
        EditText editText = this.f1898d;
        if (editText == null || i2 == -1) {
            return;
        }
        editText.setMinEms(i2);
    }

    public void setMinWidth(int i2) {
        this.f1903h = i2;
        EditText editText = this.f1898d;
        if (editText == null || i2 == -1) {
            return;
        }
        editText.setMinWidth(i2);
    }

    public void setMinWidthResource(int i2) {
        setMinWidth(getContext().getResources().getDimensionPixelSize(i2));
    }

    @Deprecated
    public void setPasswordVisibilityToggleContentDescription(int i2) {
        s sVar = this.f1896c;
        sVar.g.setContentDescription(i2 != 0 ? sVar.getResources().getText(i2) : null);
    }

    @Deprecated
    public void setPasswordVisibilityToggleDrawable(int i2) {
        s sVar = this.f1896c;
        sVar.g.setImageDrawable(i2 != 0 ? P.e.s(sVar.getContext(), i2) : null);
    }

    @Deprecated
    public void setPasswordVisibilityToggleEnabled(boolean z2) {
        s sVar = this.f1896c;
        if (z2 && sVar.f337i != 1) {
            sVar.g(1);
        } else if (z2) {
            sVar.getClass();
        } else {
            sVar.g(0);
        }
    }

    @Deprecated
    public void setPasswordVisibilityToggleTintList(ColorStateList colorStateList) {
        s sVar = this.f1896c;
        sVar.f339k = colorStateList;
        A.a.d(sVar.f332a, sVar.g, colorStateList, sVar.f340l);
    }

    @Deprecated
    public void setPasswordVisibilityToggleTintMode(PorterDuff.Mode mode) {
        s sVar = this.f1896c;
        sVar.f340l = mode;
        A.a.d(sVar.f332a, sVar.g, sVar.f339k, mode);
    }

    public void setPlaceholderText(CharSequence charSequence) {
        if (this.f1927t == null) {
            C0117c0 c0117c0 = new C0117c0(getContext(), null);
            this.f1927t = c0117c0;
            c0117c0.setId(com.fortid.cryptowallet.R.id.textinput_placeholder);
            this.f1927t.setImportantForAccessibility(2);
            h hVarD = d();
            this.f1932w = hVarD;
            hVarD.b = 67L;
            this.f1934x = d();
            setPlaceholderTextAppearance(this.f1931v);
            setPlaceholderTextColor(this.f1929u);
        }
        if (TextUtils.isEmpty(charSequence)) {
            setPlaceholderTextEnabled(false);
        } else {
            if (!this.f1925s) {
                setPlaceholderTextEnabled(true);
            }
            this.f1923r = charSequence;
        }
        EditText editText = this.f1898d;
        v(editText != null ? editText.getText() : null);
    }

    public void setPlaceholderTextAppearance(int i2) {
        this.f1931v = i2;
        C0117c0 c0117c0 = this.f1927t;
        if (c0117c0 != null) {
            c0117c0.setTextAppearance(i2);
        }
    }

    public void setPlaceholderTextColor(ColorStateList colorStateList) {
        if (this.f1929u != colorStateList) {
            this.f1929u = colorStateList;
            C0117c0 c0117c0 = this.f1927t;
            if (c0117c0 == null || colorStateList == null) {
                return;
            }
            c0117c0.setTextColor(colorStateList);
        }
    }

    public void setPrefixText(CharSequence charSequence) {
        B b = this.b;
        b.getClass();
        b.f281c = TextUtils.isEmpty(charSequence) ? null : charSequence;
        b.b.setText(charSequence);
        b.e();
    }

    public void setPrefixTextAppearance(int i2) {
        this.b.b.setTextAppearance(i2);
    }

    public void setPrefixTextColor(ColorStateList colorStateList) {
        this.b.b.setTextColor(colorStateList);
    }

    public void setShapeAppearanceModel(k kVar) {
        g gVar = this.F;
        if (gVar == null || gVar.f105a.f91a == kVar) {
            return;
        }
        this.f1881L = kVar;
        b();
    }

    public void setStartIconCheckable(boolean z2) {
        this.b.f282d.setCheckable(z2);
    }

    public void setStartIconContentDescription(CharSequence charSequence) {
        CheckableImageButton checkableImageButton = this.b.f282d;
        if (checkableImageButton.getContentDescription() != charSequence) {
            checkableImageButton.setContentDescription(charSequence);
        }
    }

    public void setStartIconDrawable(int i2) {
        setStartIconDrawable(i2 != 0 ? P.e.s(getContext(), i2) : null);
    }

    public void setStartIconMinSize(int i2) {
        B b = this.b;
        if (i2 < 0) {
            b.getClass();
            throw new IllegalArgumentException("startIconSize cannot be less than 0");
        }
        if (i2 != b.g) {
            b.g = i2;
            CheckableImageButton checkableImageButton = b.f282d;
            checkableImageButton.setMinimumWidth(i2);
            checkableImageButton.setMinimumHeight(i2);
        }
    }

    public void setStartIconOnClickListener(View.OnClickListener onClickListener) {
        B b = this.b;
        View.OnLongClickListener onLongClickListener = b.f285i;
        CheckableImageButton checkableImageButton = b.f282d;
        checkableImageButton.setOnClickListener(onClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setStartIconOnLongClickListener(View.OnLongClickListener onLongClickListener) {
        B b = this.b;
        b.f285i = onLongClickListener;
        CheckableImageButton checkableImageButton = b.f282d;
        checkableImageButton.setOnLongClickListener(onLongClickListener);
        A.a.r0(checkableImageButton, onLongClickListener);
    }

    public void setStartIconScaleType(ImageView.ScaleType scaleType) {
        B b = this.b;
        b.f284h = scaleType;
        b.f282d.setScaleType(scaleType);
    }

    public void setStartIconTintList(ColorStateList colorStateList) {
        B b = this.b;
        if (b.f283e != colorStateList) {
            b.f283e = colorStateList;
            A.a.d(b.f280a, b.f282d, colorStateList, b.f);
        }
    }

    public void setStartIconTintMode(PorterDuff.Mode mode) {
        B b = this.b;
        if (b.f != mode) {
            b.f = mode;
            A.a.d(b.f280a, b.f282d, b.f283e, mode);
        }
    }

    public void setStartIconVisible(boolean z2) {
        this.b.c(z2);
    }

    public void setSuffixText(CharSequence charSequence) {
        s sVar = this.f1896c;
        sVar.getClass();
        sVar.f344p = TextUtils.isEmpty(charSequence) ? null : charSequence;
        sVar.f345q.setText(charSequence);
        sVar.n();
    }

    public void setSuffixTextAppearance(int i2) {
        this.f1896c.f345q.setTextAppearance(i2);
    }

    public void setSuffixTextColor(ColorStateList colorStateList) {
        this.f1896c.f345q.setTextColor(colorStateList);
    }

    public void setTextInputAccessibilityDelegate(G g) {
        EditText editText = this.f1898d;
        if (editText != null) {
            J.l(editText, g);
        }
    }

    public void setTypeface(Typeface typeface) {
        if (typeface != this.f1895b0) {
            this.f1895b0 = typeface;
            this.v0.m(typeface);
            w wVar = this.f1907j;
            if (typeface != wVar.f360B) {
                wVar.f360B = typeface;
                C0117c0 c0117c0 = wVar.f375r;
                if (c0117c0 != null) {
                    c0117c0.setTypeface(typeface);
                }
                C0117c0 c0117c1 = wVar.f382y;
                if (c0117c1 != null) {
                    c0117c1.setTypeface(typeface);
                }
            }
            C0117c0 c0117c2 = this.f1917o;
            if (c0117c2 != null) {
                c0117c2.setTypeface(typeface);
            }
        }
    }

    public final void t() {
        if (this.f1884O != 1) {
            FrameLayout frameLayout = this.f1893a;
            LinearLayout.LayoutParams layoutParams = (LinearLayout.LayoutParams) frameLayout.getLayoutParams();
            int iC = c();
            if (iC != layoutParams.topMargin) {
                layoutParams.topMargin = iC;
                frameLayout.requestLayout();
            }
        }
    }

    public final void u(boolean z2, boolean z3) {
        ColorStateList colorStateList;
        C0117c0 c0117c0;
        boolean zIsEnabled = isEnabled();
        EditText editText = this.f1898d;
        boolean z4 = (editText == null || TextUtils.isEmpty(editText.getText())) ? false : true;
        EditText editText2 = this.f1898d;
        boolean z5 = editText2 != null && editText2.hasFocus();
        ColorStateList colorStateList2 = this.f1906i0;
        b bVar = this.v0;
        if (colorStateList2 != null) {
            bVar.i(colorStateList2);
        }
        if (!zIsEnabled) {
            ColorStateList colorStateList3 = this.f1906i0;
            bVar.i(ColorStateList.valueOf(colorStateList3 != null ? colorStateList3.getColorForState(new int[]{-16842910}, this.f1926s0) : this.f1926s0));
        } else if (m()) {
            C0117c0 c0117c1 = this.f1907j.f375r;
            bVar.i(c0117c1 != null ? c0117c1.getTextColors() : null);
        } else if (this.f1913m && (c0117c0 = this.f1917o) != null) {
            bVar.i(c0117c0.getTextColors());
        } else if (z5 && (colorStateList = this.f1908j0) != null && bVar.f3542k != colorStateList) {
            bVar.f3542k = colorStateList;
            bVar.h(false);
        }
        s sVar = this.f1896c;
        B b = this.b;
        if (z4 || !this.f1933w0 || (isEnabled() && z5)) {
            if (z3 || this.f1930u0) {
                ValueAnimator valueAnimator = this.f1937y0;
                if (valueAnimator != null && valueAnimator.isRunning()) {
                    this.f1937y0.cancel();
                }
                if (z2 && this.f1935x0) {
                    a(1.0f);
                } else {
                    bVar.k(1.0f);
                }
                this.f1930u0 = false;
                if (e()) {
                    j();
                }
                EditText editText3 = this.f1898d;
                v(editText3 != null ? editText3.getText() : null);
                b.f286j = false;
                b.e();
                sVar.f346r = false;
                sVar.n();
                return;
            }
            return;
        }
        if (z3 || !this.f1930u0) {
            ValueAnimator valueAnimator2 = this.f1937y0;
            if (valueAnimator2 != null && valueAnimator2.isRunning()) {
                this.f1937y0.cancel();
            }
            if (z2 && this.f1935x0) {
                a(0.0f);
            } else {
                bVar.k(0.0f);
            }
            if (e() && !((C0007h) this.F).f308x.f306q.isEmpty() && e()) {
                ((C0007h) this.F).r(0.0f, 0.0f, 0.0f, 0.0f);
            }
            this.f1930u0 = true;
            C0117c0 c0117c2 = this.f1927t;
            if (c0117c2 != null && this.f1925s) {
                c0117c2.setText((CharSequence) null);
                q.a(this.f1893a, this.f1934x);
                this.f1927t.setVisibility(4);
            }
            b.f286j = true;
            b.e();
            sVar.f346r = true;
            sVar.n();
        }
    }

    public final void v(Editable editable) {
        ((C) this.f1915n).getClass();
        int length = editable != null ? editable.length() : 0;
        FrameLayout frameLayout = this.f1893a;
        if (length != 0 || this.f1930u0) {
            C0117c0 c0117c0 = this.f1927t;
            if (c0117c0 == null || !this.f1925s) {
                return;
            }
            c0117c0.setText((CharSequence) null);
            q.a(frameLayout, this.f1934x);
            this.f1927t.setVisibility(4);
            return;
        }
        if (this.f1927t == null || !this.f1925s || TextUtils.isEmpty(this.f1923r)) {
            return;
        }
        this.f1927t.setText(this.f1923r);
        q.a(frameLayout, this.f1932w);
        this.f1927t.setVisibility(0);
        this.f1927t.bringToFront();
        announceForAccessibility(this.f1923r);
    }

    public final void w(boolean z2, boolean z3) {
        int defaultColor = this.f1916n0.getDefaultColor();
        int colorForState = this.f1916n0.getColorForState(new int[]{R.attr.state_hovered, R.attr.state_enabled}, defaultColor);
        int colorForState2 = this.f1916n0.getColorForState(new int[]{R.attr.state_activated, R.attr.state_enabled}, defaultColor);
        if (z2) {
            this.f1889T = colorForState2;
        } else if (z3) {
            this.f1889T = colorForState;
        } else {
            this.f1889T = defaultColor;
        }
    }

    public final void x() {
        C0117c0 c0117c0;
        EditText editText;
        EditText editText2;
        if (this.F == null || this.f1884O == 0) {
            return;
        }
        boolean z2 = false;
        boolean z3 = isFocused() || ((editText2 = this.f1898d) != null && editText2.hasFocus());
        if (isHovered() || ((editText = this.f1898d) != null && editText.isHovered())) {
            z2 = true;
        }
        if (!isEnabled()) {
            this.f1889T = this.f1926s0;
        } else if (m()) {
            if (this.f1916n0 != null) {
                w(z3, z2);
            } else {
                this.f1889T = getErrorCurrentTextColors();
            }
        } else if (!this.f1913m || (c0117c0 = this.f1917o) == null) {
            if (z3) {
                this.f1889T = this.f1914m0;
            } else if (z2) {
                this.f1889T = this.f1912l0;
            } else {
                this.f1889T = this.f1910k0;
            }
        } else if (this.f1916n0 != null) {
            w(z3, z2);
        } else {
            this.f1889T = c0117c0.getCurrentTextColor();
        }
        if (Build.VERSION.SDK_INT >= 29) {
            p();
        }
        s sVar = this.f1896c;
        sVar.l();
        CheckableImageButton checkableImageButton = sVar.f333c;
        ColorStateList colorStateList = sVar.f334d;
        TextInputLayout textInputLayout = sVar.f332a;
        A.a.i0(textInputLayout, checkableImageButton, colorStateList);
        ColorStateList colorStateList2 = sVar.f339k;
        CheckableImageButton checkableImageButton2 = sVar.g;
        A.a.i0(textInputLayout, checkableImageButton2, colorStateList2);
        if (sVar.b() instanceof n) {
            if (!textInputLayout.m() || checkableImageButton2.getDrawable() == null) {
                A.a.d(textInputLayout, checkableImageButton2, sVar.f339k, sVar.f340l);
            } else {
                Drawable drawableMutate = checkableImageButton2.getDrawable().mutate();
                drawableMutate.setTint(textInputLayout.getErrorCurrentTextColors());
                checkableImageButton2.setImageDrawable(drawableMutate);
            }
        }
        B b = this.b;
        A.a.i0(b.f280a, b.f282d, b.f283e);
        if (this.f1884O == 2) {
            int i2 = this.f1886Q;
            if (z3 && isEnabled()) {
                this.f1886Q = this.f1888S;
            } else {
                this.f1886Q = this.f1887R;
            }
            if (this.f1886Q != i2 && e() && !this.f1930u0) {
                if (e()) {
                    ((C0007h) this.F).r(0.0f, 0.0f, 0.0f, 0.0f);
                }
                j();
            }
        }
        if (this.f1884O == 1) {
            if (!isEnabled()) {
                this.f1890U = this.f1920p0;
            } else if (z2 && !z3) {
                this.f1890U = this.f1924r0;
            } else if (z3) {
                this.f1890U = this.f1922q0;
            } else {
                this.f1890U = this.f1918o0;
            }
        }
        b();
    }

    public void setStartIconDrawable(Drawable drawable) {
        this.b.b(drawable);
    }

    public void setHint(int i2) {
        setHint(i2 != 0 ? getResources().getText(i2) : null);
    }

    public void setStartIconContentDescription(int i2) {
        setStartIconContentDescription(i2 != 0 ? getResources().getText(i2) : null);
    }

    @Deprecated
    public void setPasswordVisibilityToggleContentDescription(CharSequence charSequence) {
        this.f1896c.g.setContentDescription(charSequence);
    }

    @Deprecated
    public void setPasswordVisibilityToggleDrawable(Drawable drawable) {
        this.f1896c.g.setImageDrawable(drawable);
    }

    public void setErrorIconDrawable(Drawable drawable) {
        this.f1896c.i(drawable);
    }

    public void setEndIconContentDescription(CharSequence charSequence) {
        CheckableImageButton checkableImageButton = this.f1896c.g;
        if (checkableImageButton.getContentDescription() != charSequence) {
            checkableImageButton.setContentDescription(charSequence);
        }
    }

    public void setEndIconDrawable(Drawable drawable) {
        s sVar = this.f1896c;
        CheckableImageButton checkableImageButton = sVar.g;
        checkableImageButton.setImageDrawable(drawable);
        if (drawable != null) {
            ColorStateList colorStateList = sVar.f339k;
            PorterDuff.Mode mode = sVar.f340l;
            TextInputLayout textInputLayout = sVar.f332a;
            A.a.d(textInputLayout, checkableImageButton, colorStateList, mode);
            A.a.i0(textInputLayout, checkableImageButton, sVar.f339k);
        }
    }
}
