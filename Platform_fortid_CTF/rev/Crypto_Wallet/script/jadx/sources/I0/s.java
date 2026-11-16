package I0;

import K.C0018j;
import K.J;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.text.TextUtils;
import android.util.SparseArray;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.view.accessibility.AccessibilityManager;
import android.widget.EditText;
import android.widget.FrameLayout;
import android.widget.ImageView;
import android.widget.LinearLayout;
import com.fortid.cryptowallet.R;
import com.google.android.material.internal.CheckableImageButton;
import com.google.android.material.textfield.TextInputLayout;
import java.util.Iterator;
import java.util.LinkedHashSet;
import java.util.WeakHashMap;
import p013j.C0117c0;

/* JADX INFO: loaded from: classes.dex */
public final class s extends LinearLayout {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final TextInputLayout f332a;
    public final FrameLayout b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final CheckableImageButton f333c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public ColorStateList f334d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public PorterDuff.Mode f335e;
    public View.OnLongClickListener f;
    public final CheckableImageButton g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final r f336h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f337i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final LinkedHashSet f338j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public ColorStateList f339k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public PorterDuff.Mode f340l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public int f341m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public ImageView.ScaleType f342n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public View.OnLongClickListener f343o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public CharSequence f344p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final C0117c0 f345q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public boolean f346r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public EditText f347s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final AccessibilityManager f348t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public l f349u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final o f350v;

    public s(TextInputLayout textInputLayout, C0018j c0018j) {
        CharSequence text;
        super(textInputLayout.getContext());
        int i2 = 0;
        this.f337i = 0;
        this.f338j = new LinkedHashSet();
        this.f350v = new o(this);
        p pVar = new p(this);
        this.f348t = (AccessibilityManager) getContext().getSystemService("accessibility");
        this.f332a = textInputLayout;
        setVisibility(8);
        setOrientation(0);
        setLayoutParams(new FrameLayout.LayoutParams(-2, -1, 8388613));
        FrameLayout frameLayout = new FrameLayout(getContext());
        this.b = frameLayout;
        frameLayout.setVisibility(8);
        frameLayout.setLayoutParams(new LinearLayout.LayoutParams(-2, -1));
        LayoutInflater layoutInflaterFrom = LayoutInflater.from(getContext());
        CheckableImageButton checkableImageButtonA = a(this, layoutInflaterFrom, R.id.text_input_error_icon);
        this.f333c = checkableImageButtonA;
        CheckableImageButton checkableImageButtonA2 = a(frameLayout, layoutInflaterFrom, R.id.text_input_end_icon);
        this.g = checkableImageButtonA2;
        this.f336h = new r(this, c0018j);
        C0117c0 c0117c0 = new C0117c0(getContext(), null);
        this.f345q = c0117c0;
        TypedArray typedArray = (TypedArray) c0018j.f460c;
        if (typedArray.hasValue(38)) {
            this.f334d = A.a.E(getContext(), c0018j, 38);
        }
        if (typedArray.hasValue(39)) {
            this.f335e = p044z0.k.g(typedArray.getInt(39, -1), null);
        }
        if (typedArray.hasValue(37)) {
            i(c0018j.h(37));
        }
        checkableImageButtonA.setContentDescription(getResources().getText(R.string.error_icon_content_description));
        WeakHashMap weakHashMap = J.f401a;
        checkableImageButtonA.setImportantForAccessibility(2);
        checkableImageButtonA.setClickable(false);
        checkableImageButtonA.setPressable(false);
        checkableImageButtonA.setFocusable(false);
        if (!typedArray.hasValue(53)) {
            if (typedArray.hasValue(32)) {
                this.f339k = A.a.E(getContext(), c0018j, 32);
            }
            if (typedArray.hasValue(33)) {
                this.f340l = p044z0.k.g(typedArray.getInt(33, -1), null);
            }
        }
        if (typedArray.hasValue(30)) {
            g(typedArray.getInt(30, 0));
            if (typedArray.hasValue(27) && checkableImageButtonA2.getContentDescription() != (text = typedArray.getText(27))) {
                checkableImageButtonA2.setContentDescription(text);
            }
            checkableImageButtonA2.setCheckable(typedArray.getBoolean(26, true));
        } else if (typedArray.hasValue(53)) {
            if (typedArray.hasValue(54)) {
                this.f339k = A.a.E(getContext(), c0018j, 54);
            }
            if (typedArray.hasValue(55)) {
                this.f340l = p044z0.k.g(typedArray.getInt(55, -1), null);
            }
            g(typedArray.getBoolean(53, false) ? 1 : 0);
            CharSequence text2 = typedArray.getText(51);
            if (checkableImageButtonA2.getContentDescription() != text2) {
                checkableImageButtonA2.setContentDescription(text2);
            }
        }
        int dimensionPixelSize = typedArray.getDimensionPixelSize(29, getResources().getDimensionPixelSize(R.dimen.mtrl_min_touch_target_size));
        if (dimensionPixelSize < 0) {
            throw new IllegalArgumentException("endIconSize cannot be less than 0");
        }
        if (dimensionPixelSize != this.f341m) {
            this.f341m = dimensionPixelSize;
            checkableImageButtonA2.setMinimumWidth(dimensionPixelSize);
            checkableImageButtonA2.setMinimumHeight(dimensionPixelSize);
            checkableImageButtonA.setMinimumWidth(dimensionPixelSize);
            checkableImageButtonA.setMinimumHeight(dimensionPixelSize);
        }
        if (typedArray.hasValue(31)) {
            ImageView.ScaleType scaleTypeO = A.a.o(typedArray.getInt(31, -1));
            this.f342n = scaleTypeO;
            checkableImageButtonA2.setScaleType(scaleTypeO);
            checkableImageButtonA.setScaleType(scaleTypeO);
        }
        c0117c0.setVisibility(8);
        c0117c0.setId(R.id.textinput_suffix_text);
        c0117c0.setLayoutParams(new LinearLayout.LayoutParams(-2, -2, 80.0f));
        c0117c0.setAccessibilityLiveRegion(1);
        c0117c0.setTextAppearance(typedArray.getResourceId(72, 0));
        if (typedArray.hasValue(73)) {
            c0117c0.setTextColor(c0018j.g(73));
        }
        CharSequence text3 = typedArray.getText(71);
        this.f344p = TextUtils.isEmpty(text3) ? null : text3;
        c0117c0.setText(text3);
        n();
        frameLayout.addView(checkableImageButtonA2);
        addView(c0117c0);
        addView(frameLayout);
        addView(checkableImageButtonA);
        textInputLayout.f1901e0.add(pVar);
        if (textInputLayout.f1898d != null) {
            pVar.a(textInputLayout);
        }
        addOnAttachStateChangeListener(new q(i2, this));
    }

    public final CheckableImageButton a(ViewGroup viewGroup, LayoutInflater layoutInflater, int i2) {
        CheckableImageButton checkableImageButton = (CheckableImageButton) layoutInflater.inflate(R.layout.design_text_input_end_icon, viewGroup, false);
        checkableImageButton.setId(i2);
        if (A.a.X(getContext())) {
            ((ViewGroup.MarginLayoutParams) checkableImageButton.getLayoutParams()).setMarginStart(0);
        }
        return checkableImageButton;
    }

    public final t b() {
        t c0005f;
        int i2 = this.f337i;
        r rVar = this.f336h;
        SparseArray sparseArray = rVar.f329a;
        t a2 = (t) sparseArray.get(i2);
        if (a2 == null) {
            s sVar = rVar.b;
            if (i2 == -1) {
                c0005f = new C0005f(sVar, 0);
            } else if (i2 != 0) {
                if (i2 == 1) {
                    a2 = new A(sVar, rVar.f331d);
                } else if (i2 == 2) {
                    c0005f = new C0004e(sVar);
                } else {
                    if (i2 != 3) {
                        throw new IllegalArgumentException(X.d.d("Invalid end icon mode: ", i2));
                    }
                    c0005f = new n(sVar);
                }
                sparseArray.append(i2, a2);
            } else {
                c0005f = new C0005f(sVar, 1);
            }
            a2 = c0005f;
            sparseArray.append(i2, a2);
        }
        return a2;
    }

    public final int c() {
        int marginStart;
        if (d() || e()) {
            CheckableImageButton checkableImageButton = this.g;
            marginStart = ((ViewGroup.MarginLayoutParams) checkableImageButton.getLayoutParams()).getMarginStart() + checkableImageButton.getMeasuredWidth();
        } else {
            marginStart = 0;
        }
        WeakHashMap weakHashMap = J.f401a;
        return this.f345q.getPaddingEnd() + getPaddingEnd() + marginStart;
    }

    public final boolean d() {
        return this.b.getVisibility() == 0 && this.g.getVisibility() == 0;
    }

    public final boolean e() {
        return this.f333c.getVisibility() == 0;
    }

    public final void f(boolean z2) {
        boolean z3;
        boolean zIsActivated;
        boolean z4;
        t tVarB = b();
        boolean zK = tVarB.k();
        CheckableImageButton checkableImageButton = this.g;
        boolean z5 = true;
        if (!zK || (z4 = checkableImageButton.f1831d) == tVarB.l()) {
            z3 = false;
        } else {
            checkableImageButton.setChecked(!z4);
            z3 = true;
        }
        if (!(tVarB instanceof n) || (zIsActivated = checkableImageButton.isActivated()) == tVarB.j()) {
            z5 = z3;
        } else {
            checkableImageButton.setActivated(!zIsActivated);
        }
        if (z2 || z5) {
            A.a.i0(this.f332a, checkableImageButton, this.f339k);
        }
    }

    public final void g(int i2) {
        if (this.f337i == i2) {
            return;
        }
        t tVarB = b();
        l lVar = this.f349u;
        AccessibilityManager accessibilityManager = this.f348t;
        if (lVar != null && accessibilityManager != null) {
            accessibilityManager.removeTouchExplorationStateChangeListener(new L.b(lVar));
        }
        this.f349u = null;
        tVarB.s();
        this.f337i = i2;
        Iterator it = this.f338j.iterator();
        if (it.hasNext()) {
            it.next().getClass();
            throw new ClassCastException();
        }
        h(i2 != 0);
        t tVarB2 = b();
        int iD = this.f336h.f330c;
        if (iD == 0) {
            iD = tVarB2.d();
        }
        Drawable drawableS = iD != 0 ? P.e.s(getContext(), iD) : null;
        CheckableImageButton checkableImageButton = this.g;
        checkableImageButton.setImageDrawable(drawableS);
        TextInputLayout textInputLayout = this.f332a;
        if (drawableS != null) {
            A.a.d(textInputLayout, checkableImageButton, this.f339k, this.f340l);
            A.a.i0(textInputLayout, checkableImageButton, this.f339k);
        }
        int iC = tVarB2.c();
        CharSequence text = iC != 0 ? getResources().getText(iC) : null;
        if (checkableImageButton.getContentDescription() != text) {
            checkableImageButton.setContentDescription(text);
        }
        checkableImageButton.setCheckable(tVarB2.k());
        if (!tVarB2.i(textInputLayout.getBoxBackgroundMode())) {
            throw new IllegalStateException("The current box background mode " + textInputLayout.getBoxBackgroundMode() + " is not supported by the end icon mode " + i2);
        }
        tVarB2.r();
        l lVarH = tVarB2.h();
        this.f349u = lVarH;
        if (lVarH != null && accessibilityManager != null) {
            WeakHashMap weakHashMap = J.f401a;
            if (isAttachedToWindow()) {
                accessibilityManager.addTouchExplorationStateChangeListener(new L.b(this.f349u));
            }
        }
        View.OnClickListener onClickListenerF = tVarB2.f();
        View.OnLongClickListener onLongClickListener = this.f343o;
        checkableImageButton.setOnClickListener(onClickListenerF);
        A.a.r0(checkableImageButton, onLongClickListener);
        EditText editText = this.f347s;
        if (editText != null) {
            tVarB2.m(editText);
            j(tVarB2);
        }
        A.a.d(textInputLayout, checkableImageButton, this.f339k, this.f340l);
        f(true);
    }

    public final void h(boolean z2) {
        if (d() != z2) {
            this.g.setVisibility(z2 ? 0 : 8);
            k();
            m();
            this.f332a.q();
        }
    }

    public final void i(Drawable drawable) {
        CheckableImageButton checkableImageButton = this.f333c;
        checkableImageButton.setImageDrawable(drawable);
        l();
        A.a.d(this.f332a, checkableImageButton, this.f334d, this.f335e);
    }

    public final void j(t tVar) {
        if (this.f347s == null) {
            return;
        }
        if (tVar.e() != null) {
            this.f347s.setOnFocusChangeListener(tVar.e());
        }
        if (tVar.g() != null) {
            this.g.setOnFocusChangeListener(tVar.g());
        }
    }

    public final void k() {
        this.b.setVisibility((this.g.getVisibility() != 0 || e()) ? 8 : 0);
        setVisibility((d() || e() || ((this.f344p == null || this.f346r) ? '\b' : (char) 0) == 0) ? 0 : 8);
    }

    public final void l() {
        CheckableImageButton checkableImageButton = this.f333c;
        Drawable drawable = checkableImageButton.getDrawable();
        TextInputLayout textInputLayout = this.f332a;
        checkableImageButton.setVisibility((drawable != null && textInputLayout.f1907j.f374q && textInputLayout.m()) ? 0 : 8);
        k();
        m();
        if (this.f337i != 0) {
            return;
        }
        textInputLayout.q();
    }

    public final void m() {
        int paddingEnd;
        TextInputLayout textInputLayout = this.f332a;
        if (textInputLayout.f1898d == null) {
            return;
        }
        if (d() || e()) {
            paddingEnd = 0;
        } else {
            EditText editText = textInputLayout.f1898d;
            WeakHashMap weakHashMap = J.f401a;
            paddingEnd = editText.getPaddingEnd();
        }
        int dimensionPixelSize = getContext().getResources().getDimensionPixelSize(R.dimen.material_input_text_to_prefix_suffix_padding);
        int paddingTop = textInputLayout.f1898d.getPaddingTop();
        int paddingBottom = textInputLayout.f1898d.getPaddingBottom();
        WeakHashMap weakHashMap2 = J.f401a;
        this.f345q.setPaddingRelative(dimensionPixelSize, paddingTop, paddingEnd, paddingBottom);
    }

    public final void n() {
        C0117c0 c0117c0 = this.f345q;
        int visibility = c0117c0.getVisibility();
        int i2 = (this.f344p == null || this.f346r) ? 8 : 0;
        if (visibility != i2) {
            b().p(i2 == 0);
        }
        k();
        c0117c0.setVisibility(i2);
        this.f332a.q();
    }
}
