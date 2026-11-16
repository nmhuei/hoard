package com.google.android.material.chip;

import F0.v;
import I.g;
import K.B;
import K.J;
import K0.a;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.RectF;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.InsetDrawable;
import android.graphics.drawable.RippleDrawable;
import android.text.TextPaint;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.util.Log;
import android.util.TypedValue;
import android.view.KeyEvent;
import android.view.MotionEvent;
import android.view.PointerIcon;
import android.view.View;
import android.view.accessibility.AccessibilityManager;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Checkable;
import android.widget.CompoundButton;
import android.widget.TextView;
import java.lang.ref.WeakReference;
import java.util.Arrays;
import java.util.Locale;
import java.util.WeakHashMap;
import p013j.r;
import p035u0.b;
import p035u0.c;
import p035u0.d;
import p035u0.e;
import p035u0.f;
import p044z0.i;
import p044z0.k;

/* JADX INFO: loaded from: classes.dex */
public class Chip extends r implements e, v, Checkable {

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public static final Rect f1737w = new Rect();

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public static final int[] f1738x = {R.attr.state_selected};

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final int[] f1739y = {R.attr.state_checkable};

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public f f1740e;
    public InsetDrawable f;
    public RippleDrawable g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public View.OnClickListener f1741h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public CompoundButton.OnCheckedChangeListener f1742i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f1743j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public boolean f1744k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public boolean f1745l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public boolean f1746m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f1747n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public int f1748o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public int f1749p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public CharSequence f1750q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final d f1751r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public boolean f1752s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final Rect f1753t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final RectF f1754u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public final b f1755v;

    public Chip(Context context, AttributeSet attributeSet) {
        int resourceId;
        int resourceId2;
        int resourceId3;
        super(a.a(context, attributeSet, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action), attributeSet, com.fortid.cryptowallet.R.attr.chipStyle);
        this.f1753t = new Rect();
        this.f1754u = new RectF();
        this.f1755v = new b(0, this);
        Context context2 = getContext();
        if (attributeSet != null) {
            if (attributeSet.getAttributeValue("http://schemas.android.com/apk/res/android", "background") != null) {
                Log.w("Chip", "Do not set the background; Chip manages its own background drawable.");
            }
            if (attributeSet.getAttributeValue("http://schemas.android.com/apk/res/android", "drawableLeft") != null) {
                throw new UnsupportedOperationException("Please set left drawable using R.attr#chipIcon.");
            }
            if (attributeSet.getAttributeValue("http://schemas.android.com/apk/res/android", "drawableStart") != null) {
                throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
            }
            if (attributeSet.getAttributeValue("http://schemas.android.com/apk/res/android", "drawableEnd") != null) {
                throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
            }
            if (attributeSet.getAttributeValue("http://schemas.android.com/apk/res/android", "drawableRight") != null) {
                throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
            }
            if (!attributeSet.getAttributeBooleanValue("http://schemas.android.com/apk/res/android", "singleLine", true) || attributeSet.getAttributeIntValue("http://schemas.android.com/apk/res/android", "lines", 1) != 1 || attributeSet.getAttributeIntValue("http://schemas.android.com/apk/res/android", "minLines", 1) != 1 || attributeSet.getAttributeIntValue("http://schemas.android.com/apk/res/android", "maxLines", 1) != 1) {
                throw new UnsupportedOperationException("Chip does not support multi-line text");
            }
            if (attributeSet.getAttributeIntValue("http://schemas.android.com/apk/res/android", "gravity", 8388627) != 8388627) {
                Log.w("Chip", "Chip text must be vertically center and start aligned");
            }
        }
        f fVar = new f(context2, attributeSet);
        int[] iArr = p016k0.a.f2840d;
        TypedArray typedArrayF = k.f(fVar.f3275e0, attributeSet, iArr, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action, new int[0]);
        fVar.f3250E0 = typedArrayF.hasValue(37);
        Context context3 = fVar.f3275e0;
        ColorStateList colorStateListF = A.a.F(context3, typedArrayF, 24);
        if (fVar.f3292x != colorStateListF) {
            fVar.f3292x = colorStateListF;
            fVar.onStateChange(fVar.getState());
        }
        ColorStateList colorStateListF2 = A.a.F(context3, typedArrayF, 11);
        if (fVar.f3294y != colorStateListF2) {
            fVar.f3294y = colorStateListF2;
            fVar.onStateChange(fVar.getState());
        }
        float dimension = typedArrayF.getDimension(19, 0.0f);
        if (fVar.f3296z != dimension) {
            fVar.f3296z = dimension;
            fVar.invalidateSelf();
            fVar.y();
        }
        if (typedArrayF.hasValue(12)) {
            fVar.E(typedArrayF.getDimension(12, 0.0f));
        }
        fVar.J(A.a.F(context3, typedArrayF, 22));
        fVar.K(typedArrayF.getDimension(23, 0.0f));
        fVar.T(A.a.F(context3, typedArrayF, 36));
        String text = typedArrayF.getText(5);
        text = text == null ? "" : text;
        if (!TextUtils.equals(fVar.f3249E, text)) {
            fVar.f3249E = text;
            fVar.f3280k0.f3575d = true;
            fVar.invalidateSelf();
            fVar.y();
        }
        C0.d dVar = (!typedArrayF.hasValue(0) || (resourceId3 = typedArrayF.getResourceId(0, 0)) == 0) ? null : new C0.d(context3, resourceId3);
        dVar.f74k = typedArrayF.getDimension(1, dVar.f74k);
        fVar.U(dVar);
        int i2 = typedArrayF.getInt(3, 0);
        if (i2 == 1) {
            fVar.f3244B0 = TextUtils.TruncateAt.START;
        } else if (i2 == 2) {
            fVar.f3244B0 = TextUtils.TruncateAt.MIDDLE;
        } else if (i2 == 3) {
            fVar.f3244B0 = TextUtils.TruncateAt.END;
        }
        fVar.I(typedArrayF.getBoolean(18, false));
        if (attributeSet != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "chipIconEnabled") != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "chipIconVisible") == null) {
            fVar.I(typedArrayF.getBoolean(15, false));
        }
        fVar.F(A.a.I(context3, typedArrayF, 14));
        if (typedArrayF.hasValue(17)) {
            fVar.H(A.a.F(context3, typedArrayF, 17));
        }
        fVar.G(typedArrayF.getDimension(16, -1.0f));
        fVar.Q(typedArrayF.getBoolean(31, false));
        if (attributeSet != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "closeIconEnabled") != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "closeIconVisible") == null) {
            fVar.Q(typedArrayF.getBoolean(26, false));
        }
        fVar.L(A.a.I(context3, typedArrayF, 25));
        fVar.P(A.a.F(context3, typedArrayF, 30));
        fVar.N(typedArrayF.getDimension(28, 0.0f));
        fVar.A(typedArrayF.getBoolean(6, false));
        fVar.D(typedArrayF.getBoolean(10, false));
        if (attributeSet != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "checkedIconEnabled") != null && attributeSet.getAttributeValue("http://schemas.android.com/apk/res-auto", "checkedIconVisible") == null) {
            fVar.D(typedArrayF.getBoolean(8, false));
        }
        fVar.B(A.a.I(context3, typedArrayF, 7));
        if (typedArrayF.hasValue(9)) {
            fVar.C(A.a.F(context3, typedArrayF, 9));
        }
        fVar.f3265U = (!typedArrayF.hasValue(39) || (resourceId2 = typedArrayF.getResourceId(39, 0)) == 0) ? null : p018l0.b.a(context3, resourceId2);
        fVar.f3266V = (!typedArrayF.hasValue(33) || (resourceId = typedArrayF.getResourceId(33, 0)) == 0) ? null : p018l0.b.a(context3, resourceId);
        float dimension2 = typedArrayF.getDimension(21, 0.0f);
        if (fVar.f3267W != dimension2) {
            fVar.f3267W = dimension2;
            fVar.invalidateSelf();
            fVar.y();
        }
        fVar.S(typedArrayF.getDimension(35, 0.0f));
        fVar.R(typedArrayF.getDimension(34, 0.0f));
        float dimension3 = typedArrayF.getDimension(41, 0.0f);
        if (fVar.f3270Z != dimension3) {
            fVar.f3270Z = dimension3;
            fVar.invalidateSelf();
            fVar.y();
        }
        float dimension4 = typedArrayF.getDimension(40, 0.0f);
        if (fVar.f3271a0 != dimension4) {
            fVar.f3271a0 = dimension4;
            fVar.invalidateSelf();
            fVar.y();
        }
        fVar.O(typedArrayF.getDimension(29, 0.0f));
        fVar.M(typedArrayF.getDimension(27, 0.0f));
        float dimension5 = typedArrayF.getDimension(13, 0.0f);
        if (fVar.f3274d0 != dimension5) {
            fVar.f3274d0 = dimension5;
            fVar.invalidateSelf();
            fVar.y();
        }
        fVar.f3248D0 = typedArrayF.getDimensionPixelSize(4, Integer.MAX_VALUE);
        typedArrayF.recycle();
        k.a(context2, attributeSet, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action);
        k.b(context2, attributeSet, iArr, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action, new int[0]);
        TypedArray typedArrayObtainStyledAttributes = context2.obtainStyledAttributes(attributeSet, iArr, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action);
        this.f1747n = typedArrayObtainStyledAttributes.getBoolean(32, false);
        this.f1749p = (int) Math.ceil(typedArrayObtainStyledAttributes.getDimension(20, (float) Math.ceil(TypedValue.applyDimension(1, 48, getContext().getResources().getDisplayMetrics()))));
        typedArrayObtainStyledAttributes.recycle();
        setChipDrawable(fVar);
        fVar.k(B.e(this));
        k.a(context2, attributeSet, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action);
        k.b(context2, attributeSet, iArr, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action, new int[0]);
        TypedArray typedArrayObtainStyledAttributes2 = context2.obtainStyledAttributes(attributeSet, iArr, com.fortid.cryptowallet.R.attr.chipStyle, com.fortid.cryptowallet.R.style.Widget_MaterialComponents_Chip_Action);
        boolean zHasValue = typedArrayObtainStyledAttributes2.hasValue(37);
        typedArrayObtainStyledAttributes2.recycle();
        this.f1751r = new d(this, this);
        e();
        if (!zHasValue) {
            setOutlineProvider(new c(this));
        }
        setChecked(this.f1743j);
        setText(fVar.f3249E);
        setEllipsize(fVar.f3244B0);
        h();
        if (!this.f1740e.f3246C0) {
            setLines(1);
            setHorizontallyScrolling(true);
        }
        setGravity(8388627);
        g();
        if (this.f1747n) {
            setMinHeight(this.f1749p);
        }
        this.f1748o = getLayoutDirection();
        super.setOnCheckedChangeListener(new CompoundButton.OnCheckedChangeListener() { // from class: u0.a
            @Override // android.widget.CompoundButton.OnCheckedChangeListener
            public final void onCheckedChanged(CompoundButton compoundButton, boolean z2) {
                CompoundButton.OnCheckedChangeListener onCheckedChangeListener = this.f3236a.f1742i;
                if (onCheckedChangeListener != null) {
                    onCheckedChangeListener.onCheckedChanged(compoundButton, z2);
                }
            }
        });
    }

    private RectF getCloseIconTouchBounds() {
        RectF rectF = this.f1754u;
        rectF.setEmpty();
        if (c() && this.f1741h != null) {
            f fVar = this.f1740e;
            Rect bounds = fVar.getBounds();
            rectF.setEmpty();
            if (fVar.X()) {
                float f = fVar.f3274d0 + fVar.f3273c0 + fVar.f3259O + fVar.f3272b0 + fVar.f3271a0;
                if (fVar.getLayoutDirection() == 0) {
                    float f2 = bounds.right;
                    rectF.right = f2;
                    rectF.left = f2 - f;
                } else {
                    float f3 = bounds.left;
                    rectF.left = f3;
                    rectF.right = f3 + f;
                }
                rectF.top = bounds.top;
                rectF.bottom = bounds.bottom;
            }
        }
        return rectF;
    }

    /* JADX INFO: Access modifiers changed from: private */
    public Rect getCloseIconTouchBoundsInt() {
        RectF closeIconTouchBounds = getCloseIconTouchBounds();
        int i2 = (int) closeIconTouchBounds.left;
        int i3 = (int) closeIconTouchBounds.top;
        int i4 = (int) closeIconTouchBounds.right;
        int i5 = (int) closeIconTouchBounds.bottom;
        Rect rect = this.f1753t;
        rect.set(i2, i3, i4, i5);
        return rect;
    }

    private C0.d getTextAppearance() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3280k0.f;
        }
        return null;
    }

    private void setCloseIconHovered(boolean z2) {
        if (this.f1745l != z2) {
            this.f1745l = z2;
            refreshDrawableState();
        }
    }

    private void setCloseIconPressed(boolean z2) {
        if (this.f1744k != z2) {
            this.f1744k = z2;
            refreshDrawableState();
        }
    }

    public final void b(int i2) {
        this.f1749p = i2;
        if (!this.f1747n) {
            InsetDrawable insetDrawable = this.f;
            if (insetDrawable == null) {
                int[] iArr = D0.a.f78a;
                f();
                return;
            } else {
                if (insetDrawable != null) {
                    this.f = null;
                    setMinWidth(0);
                    setMinHeight((int) getChipMinHeight());
                    int[] iArr2 = D0.a.f78a;
                    f();
                    return;
                }
                return;
            }
        }
        int iMax = Math.max(0, i2 - ((int) this.f1740e.f3296z));
        int iMax2 = Math.max(0, i2 - this.f1740e.getIntrinsicWidth());
        if (iMax2 <= 0 && iMax <= 0) {
            InsetDrawable insetDrawable2 = this.f;
            if (insetDrawable2 == null) {
                int[] iArr3 = D0.a.f78a;
                f();
                return;
            } else {
                if (insetDrawable2 != null) {
                    this.f = null;
                    setMinWidth(0);
                    setMinHeight((int) getChipMinHeight());
                    int[] iArr4 = D0.a.f78a;
                    f();
                    return;
                }
                return;
            }
        }
        int i3 = iMax2 > 0 ? iMax2 / 2 : 0;
        int i4 = iMax > 0 ? iMax / 2 : 0;
        if (this.f != null) {
            Rect rect = new Rect();
            this.f.getPadding(rect);
            if (rect.top == i4 && rect.bottom == i4 && rect.left == i3 && rect.right == i3) {
                int[] iArr5 = D0.a.f78a;
                f();
                return;
            }
        }
        if (getMinHeight() != i2) {
            setMinHeight(i2);
        }
        if (getMinWidth() != i2) {
            setMinWidth(i2);
        }
        this.f = new InsetDrawable((Drawable) this.f1740e, i3, i4, i3, i4);
        int[] iArr6 = D0.a.f78a;
        f();
    }

    public final boolean c() {
        f fVar = this.f1740e;
        if (fVar != null) {
            Object obj = fVar.f3256L;
            if (obj == null) {
                obj = null;
            } else if (obj instanceof D.b) {
                obj = null;
            }
            if (obj != null) {
                return true;
            }
        }
        return false;
    }

    public final boolean d() {
        f fVar = this.f1740e;
        return fVar != null && fVar.f3261Q;
    }

    @Override // android.view.View
    public final boolean dispatchHoverEvent(MotionEvent motionEvent) {
        int i2;
        if (!this.f1752s) {
            return super.dispatchHoverEvent(motionEvent);
        }
        d dVar = this.f1751r;
        AccessibilityManager accessibilityManager = dVar.f545h;
        if (accessibilityManager.isEnabled() && accessibilityManager.isTouchExplorationEnabled()) {
            int action = motionEvent.getAction();
            if (action == 7 || action == 9) {
                float x2 = motionEvent.getX();
                float y2 = motionEvent.getY();
                Chip chip = dVar.f3239q;
                int i3 = (chip.c() && chip.getCloseIconTouchBounds().contains(x2, y2)) ? 1 : 0;
                int i4 = dVar.f550m;
                if (i4 != i3) {
                    dVar.f550m = i3;
                    dVar.q(i3, 128);
                    dVar.q(i4, 256);
                }
                if (i3 != Integer.MIN_VALUE) {
                    return true;
                }
            } else if (action == 10 && (i2 = dVar.f550m) != Integer.MIN_VALUE) {
                if (i2 == Integer.MIN_VALUE) {
                    return true;
                }
                dVar.f550m = Integer.MIN_VALUE;
                dVar.q(i2, 256);
                return true;
            }
        }
        return super.dispatchHoverEvent(motionEvent);
    }

    /* JADX WARN: Code duplicated, block: B:31:0x0058  */
    /* JADX WARN: Code duplicated, block: B:37:0x0068  */
    /* JADX WARN: Code duplicated, block: B:39:0x006c  */
    /* JADX WARN: Code duplicated, block: B:40:0x0071 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:41:0x0073  */
    /* JADX WARN: Code duplicated, block: B:43:0x007a  */
    /* JADX WARN: Code duplicated, block: B:46:0x0082  */
    @Override // android.view.View
    public final boolean dispatchKeyEvent(KeyEvent keyEvent) {
        int i2;
        Chip chip;
        View.OnClickListener onClickListener;
        if (!this.f1752s) {
            return super.dispatchKeyEvent(keyEvent);
        }
        d dVar = this.f1751r;
        dVar.getClass();
        boolean zM = false;
        int i3 = 0;
        zM = false;
        zM = false;
        zM = false;
        zM = false;
        zM = false;
        if (keyEvent.getAction() != 1) {
            int keyCode = keyEvent.getKeyCode();
            if (keyCode != 61) {
                int i4 = 66;
                if (keyCode != 66) {
                    switch (keyCode) {
                        case 19:
                        case 20:
                        case 21:
                        case 22:
                            if (keyEvent.hasNoModifiers()) {
                                if (keyCode == 19) {
                                    i4 = 33;
                                } else if (keyCode == 21) {
                                    i4 = 17;
                                } else if (keyCode != 22) {
                                    i4 = 130;
                                }
                                int repeatCount = keyEvent.getRepeatCount() + 1;
                                boolean z2 = false;
                                while (i3 < repeatCount && dVar.m(i4, null)) {
                                    i3++;
                                    z2 = true;
                                }
                                zM = z2;
                            }
                            break;
                        case 23:
                            if (keyEvent.hasNoModifiers() && keyEvent.getRepeatCount() == 0) {
                                i2 = dVar.f549l;
                                if (i2 != Integer.MIN_VALUE) {
                                    chip = dVar.f3239q;
                                    if (i2 == 0) {
                                        chip.performClick();
                                    } else if (i2 == 1) {
                                        chip.playSoundEffect(0);
                                        onClickListener = chip.f1741h;
                                        if (onClickListener != null) {
                                            onClickListener.onClick(chip);
                                        }
                                        if (chip.f1752s) {
                                            chip.f1751r.q(1, 1);
                                        }
                                    }
                                }
                                zM = true;
                            }
                            break;
                    }
                } else if (keyEvent.hasNoModifiers()) {
                    i2 = dVar.f549l;
                    if (i2 != Integer.MIN_VALUE) {
                        chip = dVar.f3239q;
                        if (i2 == 0) {
                            chip.performClick();
                        } else if (i2 == 1) {
                            chip.playSoundEffect(0);
                            onClickListener = chip.f1741h;
                            if (onClickListener != null) {
                                onClickListener.onClick(chip);
                            }
                            if (chip.f1752s) {
                                chip.f1751r.q(1, 1);
                            }
                        }
                    }
                    zM = true;
                }
            } else if (keyEvent.hasNoModifiers()) {
                zM = dVar.m(2, null);
            } else if (keyEvent.hasModifiers(1)) {
                zM = dVar.m(1, null);
            }
        }
        if (!zM || dVar.f549l == Integer.MIN_VALUE) {
            return super.dispatchKeyEvent(keyEvent);
        }
        return true;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r2v0, types: [boolean, int] */
    @Override // p013j.r, android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final void drawableStateChanged() {
        int i2;
        int i3;
        super.drawableStateChanged();
        f fVar = this.f1740e;
        boolean z2 = false;
        if (fVar != null && f.x(fVar.f3256L)) {
            f fVar2 = this.f1740e;
            ?? IsEnabled = isEnabled();
            if (this.f1746m) {
                i2 = IsEnabled;
                i2 = IsEnabled + 1;
            }
            i2 = IsEnabled;
            int i4 = i2;
            if (this.f1745l) {
                i4 = i2 + 1;
            }
            int i5 = i4;
            if (this.f1744k) {
                i5 = i4 + 1;
            }
            int i6 = i5;
            if (isChecked()) {
                i6 = i5 + 1;
            }
            int[] iArr = new int[i6];
            if (isEnabled()) {
                iArr[0] = 16842910;
                i3 = 1;
            } else {
                i3 = 0;
            }
            if (this.f1746m) {
                iArr[i3] = 16842908;
                i3++;
            }
            if (this.f1745l) {
                iArr[i3] = 16843623;
                i3++;
            }
            if (this.f1744k) {
                iArr[i3] = 16842919;
                i3++;
            }
            if (isChecked()) {
                iArr[i3] = 16842913;
            }
            if (!Arrays.equals(fVar2.f3295y0, iArr)) {
                fVar2.f3295y0 = iArr;
                if (fVar2.X()) {
                    z2 = fVar2.z(fVar2.getState(), iArr);
                }
            }
        }
        if (z2) {
            invalidate();
        }
    }

    public final void e() {
        f fVar;
        if (!c() || (fVar = this.f1740e) == null || !fVar.f3255K || this.f1741h == null) {
            J.l(this, null);
            this.f1752s = false;
        } else {
            J.l(this, this.f1751r);
            this.f1752s = true;
        }
    }

    public final void f() {
        this.g = new RippleDrawable(D0.a.a(this.f1740e.f3247D), getBackgroundDrawable(), null);
        this.f1740e.getClass();
        RippleDrawable rippleDrawable = this.g;
        WeakHashMap weakHashMap = J.f401a;
        setBackground(rippleDrawable);
        g();
    }

    public final void g() {
        f fVar;
        if (TextUtils.isEmpty(getText()) || (fVar = this.f1740e) == null) {
            return;
        }
        int iU = (int) (fVar.u() + fVar.f3274d0 + fVar.f3271a0);
        f fVar2 = this.f1740e;
        int iT = (int) (fVar2.t() + fVar2.f3267W + fVar2.f3270Z);
        if (this.f != null) {
            Rect rect = new Rect();
            this.f.getPadding(rect);
            iT += rect.left;
            iU += rect.right;
        }
        int paddingTop = getPaddingTop();
        int paddingBottom = getPaddingBottom();
        WeakHashMap weakHashMap = J.f401a;
        setPaddingRelative(iT, paddingTop, iU, paddingBottom);
    }

    @Override // android.widget.CheckBox, android.widget.CompoundButton, android.widget.Button, android.widget.TextView, android.view.View
    public CharSequence getAccessibilityClassName() {
        if (!TextUtils.isEmpty(this.f1750q)) {
            return this.f1750q;
        }
        if (!d()) {
            return isClickable() ? "android.widget.Button" : "android.view.View";
        }
        getParent();
        return "android.widget.Button";
    }

    public Drawable getBackgroundDrawable() {
        InsetDrawable insetDrawable = this.f;
        return insetDrawable == null ? this.f1740e : insetDrawable;
    }

    public Drawable getCheckedIcon() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3263S;
        }
        return null;
    }

    public ColorStateList getCheckedIconTint() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3264T;
        }
        return null;
    }

    public ColorStateList getChipBackgroundColor() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3294y;
        }
        return null;
    }

    public float getChipCornerRadius() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return Math.max(0.0f, fVar.v());
        }
        return 0.0f;
    }

    public Drawable getChipDrawable() {
        return this.f1740e;
    }

    public float getChipEndPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3274d0;
        }
        return 0.0f;
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r1v2, types: [android.graphics.drawable.Drawable] */
    public Drawable getChipIcon() {
        Object obj;
        f fVar = this.f1740e;
        if (fVar == null || (obj = fVar.f3251G) == null) {
            return null;
        }
        if (obj instanceof D.b) {
            obj = null;
        }
        return obj;
    }

    public float getChipIconSize() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3253I;
        }
        return 0.0f;
    }

    public ColorStateList getChipIconTint() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3252H;
        }
        return null;
    }

    public float getChipMinHeight() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3296z;
        }
        return 0.0f;
    }

    public float getChipStartPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3267W;
        }
        return 0.0f;
    }

    public ColorStateList getChipStrokeColor() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3243B;
        }
        return null;
    }

    public float getChipStrokeWidth() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3245C;
        }
        return 0.0f;
    }

    @Deprecated
    public CharSequence getChipText() {
        return getText();
    }

    /* JADX WARN: Multi-variable type inference failed */
    /* JADX WARN: Type inference failed for: r1v2, types: [android.graphics.drawable.Drawable] */
    public Drawable getCloseIcon() {
        Object obj;
        f fVar = this.f1740e;
        if (fVar == null || (obj = fVar.f3256L) == null) {
            return null;
        }
        if (obj instanceof D.b) {
            obj = null;
        }
        return obj;
    }

    public CharSequence getCloseIconContentDescription() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3260P;
        }
        return null;
    }

    public float getCloseIconEndPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3273c0;
        }
        return 0.0f;
    }

    public float getCloseIconSize() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3259O;
        }
        return 0.0f;
    }

    public float getCloseIconStartPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3272b0;
        }
        return 0.0f;
    }

    public ColorStateList getCloseIconTint() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3258N;
        }
        return null;
    }

    @Override // android.widget.TextView
    public TextUtils.TruncateAt getEllipsize() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3244B0;
        }
        return null;
    }

    @Override // android.widget.TextView, android.view.View
    public final void getFocusedRect(Rect rect) {
        if (this.f1752s) {
            d dVar = this.f1751r;
            if (dVar.f549l == 1 || dVar.f548k == 1) {
                rect.set(getCloseIconTouchBoundsInt());
                return;
            }
        }
        super.getFocusedRect(rect);
    }

    public p018l0.b getHideMotionSpec() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3266V;
        }
        return null;
    }

    public float getIconEndPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3269Y;
        }
        return 0.0f;
    }

    public float getIconStartPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3268X;
        }
        return 0.0f;
    }

    public ColorStateList getRippleColor() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3247D;
        }
        return null;
    }

    public F0.k getShapeAppearanceModel() {
        return this.f1740e.f105a.f91a;
    }

    public p018l0.b getShowMotionSpec() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3265U;
        }
        return null;
    }

    public float getTextEndPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3271a0;
        }
        return 0.0f;
    }

    public float getTextStartPadding() {
        f fVar = this.f1740e;
        if (fVar != null) {
            return fVar.f3270Z;
        }
        return 0.0f;
    }

    public final void h() {
        TextPaint paint = getPaint();
        f fVar = this.f1740e;
        if (fVar != null) {
            paint.drawableState = fVar.getState();
        }
        C0.d textAppearance = getTextAppearance();
        if (textAppearance != null) {
            textAppearance.e(getContext(), paint, this.f1755v);
        }
    }

    @Override // android.widget.TextView, android.view.View
    public final void onAttachedToWindow() {
        super.onAttachedToWindow();
        A.a.u0(this, this.f1740e);
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        int[] iArrOnCreateDrawableState = super.onCreateDrawableState(i2 + 2);
        if (isChecked()) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1738x);
        }
        if (d()) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f1739y);
        }
        return iArrOnCreateDrawableState;
    }

    @Override // android.widget.TextView, android.view.View
    public final void onFocusChanged(boolean z2, int i2, Rect rect) {
        super.onFocusChanged(z2, i2, rect);
        if (this.f1752s) {
            d dVar = this.f1751r;
            int i3 = dVar.f549l;
            if (i3 != Integer.MIN_VALUE) {
                dVar.j(i3);
            }
            if (z2) {
                dVar.m(i2, rect);
            }
        }
    }

    @Override // android.view.View
    public final boolean onHoverEvent(MotionEvent motionEvent) {
        int actionMasked = motionEvent.getActionMasked();
        if (actionMasked == 7) {
            setCloseIconHovered(getCloseIconTouchBounds().contains(motionEvent.getX(), motionEvent.getY()));
        } else if (actionMasked == 10) {
            setCloseIconHovered(false);
        }
        return super.onHoverEvent(motionEvent);
    }

    @Override // android.view.View
    public final void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        accessibilityNodeInfo.setClassName(getAccessibilityClassName());
        accessibilityNodeInfo.setCheckable(d());
        accessibilityNodeInfo.setClickable(isClickable());
        getParent();
    }

    @Override // android.widget.Button, android.widget.TextView, android.view.View
    public final PointerIcon onResolvePointerIcon(MotionEvent motionEvent, int i2) {
        return (getCloseIconTouchBounds().contains(motionEvent.getX(), motionEvent.getY()) && isEnabled()) ? PointerIcon.getSystemIcon(getContext(), 1002) : super.onResolvePointerIcon(motionEvent, i2);
    }

    @Override // android.widget.TextView, android.view.View
    public final void onRtlPropertiesChanged(int i2) {
        super.onRtlPropertiesChanged(i2);
        if (this.f1748o != i2) {
            this.f1748o = i2;
            g();
        }
    }

    @Override // android.widget.TextView, android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        boolean z2;
        int actionMasked = motionEvent.getActionMasked();
        boolean zContains = getCloseIconTouchBounds().contains(motionEvent.getX(), motionEvent.getY());
        if (actionMasked != 0) {
            if (actionMasked != 1) {
                if (actionMasked != 2) {
                    if (actionMasked != 3) {
                    }
                } else if (this.f1744k) {
                    if (!zContains) {
                        setCloseIconPressed(false);
                    }
                    z2 = true;
                }
                z2 = false;
            } else {
                if (this.f1744k) {
                    playSoundEffect(0);
                    View.OnClickListener onClickListener = this.f1741h;
                    if (onClickListener != null) {
                        onClickListener.onClick(this);
                    }
                    if (this.f1752s) {
                        this.f1751r.q(1, 1);
                    }
                    z2 = true;
                }
                setCloseIconPressed(false);
            }
            z2 = false;
            setCloseIconPressed(false);
        } else if (zContains) {
            setCloseIconPressed(true);
            z2 = true;
        } else {
            z2 = false;
        }
        return z2 || super.onTouchEvent(motionEvent);
    }

    public void setAccessibilityClassName(CharSequence charSequence) {
        this.f1750q = charSequence;
    }

    @Override // android.view.View
    public void setBackground(Drawable drawable) {
        if (drawable == getBackgroundDrawable() || drawable == this.g) {
            super.setBackground(drawable);
        } else {
            Log.w("Chip", "Do not set the background; Chip manages its own background drawable.");
        }
    }

    @Override // android.view.View
    public void setBackgroundColor(int i2) {
        Log.w("Chip", "Do not set the background color; Chip manages its own background drawable.");
    }

    @Override // p013j.r, android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        if (drawable == getBackgroundDrawable() || drawable == this.g) {
            super.setBackgroundDrawable(drawable);
        } else {
            Log.w("Chip", "Do not set the background drawable; Chip manages its own background drawable.");
        }
    }

    @Override // p013j.r, android.view.View
    public void setBackgroundResource(int i2) {
        Log.w("Chip", "Do not set the background resource; Chip manages its own background drawable.");
    }

    @Override // android.view.View
    public void setBackgroundTintList(ColorStateList colorStateList) {
        Log.w("Chip", "Do not set the background tint list; Chip manages its own background drawable.");
    }

    @Override // android.view.View
    public void setBackgroundTintMode(PorterDuff.Mode mode) {
        Log.w("Chip", "Do not set the background tint mode; Chip manages its own background drawable.");
    }

    public void setCheckable(boolean z2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.A(z2);
        }
    }

    public void setCheckableResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.A(fVar.f3275e0.getResources().getBoolean(i2));
        }
    }

    @Override // android.widget.CompoundButton, android.widget.Checkable
    public void setChecked(boolean z2) {
        f fVar = this.f1740e;
        if (fVar == null) {
            this.f1743j = z2;
        } else if (fVar.f3261Q) {
            super.setChecked(z2);
        }
    }

    public void setCheckedIcon(Drawable drawable) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.B(drawable);
        }
    }

    @Deprecated
    public void setCheckedIconEnabled(boolean z2) {
        setCheckedIconVisible(z2);
    }

    @Deprecated
    public void setCheckedIconEnabledResource(int i2) {
        setCheckedIconVisible(i2);
    }

    public void setCheckedIconResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.B(P.e.s(fVar.f3275e0, i2));
        }
    }

    public void setCheckedIconTint(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.C(colorStateList);
        }
    }

    public void setCheckedIconTintResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.C(A.a.D(fVar.f3275e0, i2));
        }
    }

    public void setCheckedIconVisible(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.D(fVar.f3275e0.getResources().getBoolean(i2));
        }
    }

    public void setChipBackgroundColor(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3294y == colorStateList) {
            return;
        }
        fVar.f3294y = colorStateList;
        fVar.onStateChange(fVar.getState());
    }

    public void setChipBackgroundColorResource(int i2) {
        ColorStateList colorStateListD;
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3294y == (colorStateListD = A.a.D(fVar.f3275e0, i2))) {
            return;
        }
        fVar.f3294y = colorStateListD;
        fVar.onStateChange(fVar.getState());
    }

    @Deprecated
    public void setChipCornerRadius(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.E(f);
        }
    }

    @Deprecated
    public void setChipCornerRadiusResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.E(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setChipDrawable(f fVar) {
        f fVar2 = this.f1740e;
        if (fVar2 != fVar) {
            if (fVar2 != null) {
                fVar2.A0 = new WeakReference(null);
            }
            this.f1740e = fVar;
            fVar.f3246C0 = false;
            fVar.A0 = new WeakReference(this);
            b(this.f1749p);
        }
    }

    public void setChipEndPadding(float f) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3274d0 == f) {
            return;
        }
        fVar.f3274d0 = f;
        fVar.invalidateSelf();
        fVar.y();
    }

    public void setChipEndPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            float dimension = fVar.f3275e0.getResources().getDimension(i2);
            if (fVar.f3274d0 != dimension) {
                fVar.f3274d0 = dimension;
                fVar.invalidateSelf();
                fVar.y();
            }
        }
    }

    public void setChipIcon(Drawable drawable) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.F(drawable);
        }
    }

    @Deprecated
    public void setChipIconEnabled(boolean z2) {
        setChipIconVisible(z2);
    }

    @Deprecated
    public void setChipIconEnabledResource(int i2) {
        setChipIconVisible(i2);
    }

    public void setChipIconResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.F(P.e.s(fVar.f3275e0, i2));
        }
    }

    public void setChipIconSize(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.G(f);
        }
    }

    public void setChipIconSizeResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.G(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setChipIconTint(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.H(colorStateList);
        }
    }

    public void setChipIconTintResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.H(A.a.D(fVar.f3275e0, i2));
        }
    }

    public void setChipIconVisible(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.I(fVar.f3275e0.getResources().getBoolean(i2));
        }
    }

    public void setChipMinHeight(float f) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3296z == f) {
            return;
        }
        fVar.f3296z = f;
        fVar.invalidateSelf();
        fVar.y();
    }

    public void setChipMinHeightResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            float dimension = fVar.f3275e0.getResources().getDimension(i2);
            if (fVar.f3296z != dimension) {
                fVar.f3296z = dimension;
                fVar.invalidateSelf();
                fVar.y();
            }
        }
    }

    public void setChipStartPadding(float f) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3267W == f) {
            return;
        }
        fVar.f3267W = f;
        fVar.invalidateSelf();
        fVar.y();
    }

    public void setChipStartPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            float dimension = fVar.f3275e0.getResources().getDimension(i2);
            if (fVar.f3267W != dimension) {
                fVar.f3267W = dimension;
                fVar.invalidateSelf();
                fVar.y();
            }
        }
    }

    public void setChipStrokeColor(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.J(colorStateList);
        }
    }

    public void setChipStrokeColorResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.J(A.a.D(fVar.f3275e0, i2));
        }
    }

    public void setChipStrokeWidth(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.K(f);
        }
    }

    public void setChipStrokeWidthResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.K(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    @Deprecated
    public void setChipText(CharSequence charSequence) {
        setText(charSequence);
    }

    @Deprecated
    public void setChipTextResource(int i2) {
        setText(getResources().getString(i2));
    }

    public void setCloseIcon(Drawable drawable) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.L(drawable);
        }
        e();
    }

    public void setCloseIconContentDescription(CharSequence charSequence) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3260P == charSequence) {
            return;
        }
        String str = I.b.b;
        I.b bVar = TextUtils.getLayoutDirectionFromLocale(Locale.getDefault()) == 1 ? I.b.f269e : I.b.f268d;
        bVar.getClass();
        I.f fVar2 = g.f276a;
        fVar.f3260P = bVar.c(charSequence);
        fVar.invalidateSelf();
    }

    @Deprecated
    public void setCloseIconEnabled(boolean z2) {
        setCloseIconVisible(z2);
    }

    @Deprecated
    public void setCloseIconEnabledResource(int i2) {
        setCloseIconVisible(i2);
    }

    public void setCloseIconEndPadding(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.M(f);
        }
    }

    public void setCloseIconEndPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.M(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setCloseIconResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.L(P.e.s(fVar.f3275e0, i2));
        }
        e();
    }

    public void setCloseIconSize(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.N(f);
        }
    }

    public void setCloseIconSizeResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.N(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setCloseIconStartPadding(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.O(f);
        }
    }

    public void setCloseIconStartPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.O(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setCloseIconTint(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.P(colorStateList);
        }
    }

    public void setCloseIconTintResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.P(A.a.D(fVar.f3275e0, i2));
        }
    }

    public void setCloseIconVisible(int i2) {
        setCloseIconVisible(getResources().getBoolean(i2));
    }

    @Override // p013j.r, android.widget.TextView
    public final void setCompoundDrawables(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        if (drawable != null) {
            throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
        }
        if (drawable3 != null) {
            throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
        }
        super.setCompoundDrawables(drawable, drawable2, drawable3, drawable4);
    }

    @Override // p013j.r, android.widget.TextView
    public final void setCompoundDrawablesRelative(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        if (drawable != null) {
            throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
        }
        if (drawable3 != null) {
            throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
        }
        super.setCompoundDrawablesRelative(drawable, drawable2, drawable3, drawable4);
    }

    @Override // android.widget.TextView
    public final void setCompoundDrawablesRelativeWithIntrinsicBounds(int i2, int i3, int i4, int i5) {
        if (i2 != 0) {
            throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
        }
        if (i4 != 0) {
            throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
        }
        super.setCompoundDrawablesRelativeWithIntrinsicBounds(i2, i3, i4, i5);
    }

    @Override // android.widget.TextView
    public final void setCompoundDrawablesWithIntrinsicBounds(int i2, int i3, int i4, int i5) {
        if (i2 != 0) {
            throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
        }
        if (i4 != 0) {
            throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
        }
        super.setCompoundDrawablesWithIntrinsicBounds(i2, i3, i4, i5);
    }

    @Override // android.view.View
    public void setElevation(float f) {
        super.setElevation(f);
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.k(f);
        }
    }

    @Override // android.widget.TextView
    public void setEllipsize(TextUtils.TruncateAt truncateAt) {
        if (this.f1740e == null) {
            return;
        }
        if (truncateAt == TextUtils.TruncateAt.MARQUEE) {
            throw new UnsupportedOperationException("Text within a chip are not allowed to scroll.");
        }
        super.setEllipsize(truncateAt);
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3244B0 = truncateAt;
        }
    }

    public void setEnsureMinTouchTargetSize(boolean z2) {
        this.f1747n = z2;
        b(this.f1749p);
    }

    @Override // android.widget.TextView
    public void setGravity(int i2) {
        if (i2 != 8388627) {
            Log.w("Chip", "Chip text must be vertically center and start aligned");
        } else {
            super.setGravity(i2);
        }
    }

    public void setHideMotionSpec(p018l0.b bVar) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3266V = bVar;
        }
    }

    public void setHideMotionSpecResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3266V = p018l0.b.a(fVar.f3275e0, i2);
        }
    }

    public void setIconEndPadding(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.R(f);
        }
    }

    public void setIconEndPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.R(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setIconStartPadding(float f) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.S(f);
        }
    }

    public void setIconStartPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.S(fVar.f3275e0.getResources().getDimension(i2));
        }
    }

    public void setInternalOnCheckedChangeListener(p044z0.e eVar) {
    }

    @Override // android.view.View
    public void setLayoutDirection(int i2) {
        if (this.f1740e == null) {
            return;
        }
        super.setLayoutDirection(i2);
    }

    @Override // android.widget.TextView
    public void setLines(int i2) {
        if (i2 > 1) {
            throw new UnsupportedOperationException("Chip does not support multi-line text");
        }
        super.setLines(i2);
    }

    @Override // android.widget.TextView
    public void setMaxLines(int i2) {
        if (i2 > 1) {
            throw new UnsupportedOperationException("Chip does not support multi-line text");
        }
        super.setMaxLines(i2);
    }

    @Override // android.widget.TextView
    public void setMaxWidth(int i2) {
        super.setMaxWidth(i2);
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3248D0 = i2;
        }
    }

    @Override // android.widget.TextView
    public void setMinLines(int i2) {
        if (i2 > 1) {
            throw new UnsupportedOperationException("Chip does not support multi-line text");
        }
        super.setMinLines(i2);
    }

    @Override // android.widget.CompoundButton
    public void setOnCheckedChangeListener(CompoundButton.OnCheckedChangeListener onCheckedChangeListener) {
        this.f1742i = onCheckedChangeListener;
    }

    public void setOnCloseIconClickListener(View.OnClickListener onClickListener) {
        this.f1741h = onClickListener;
        e();
    }

    public void setRippleColor(ColorStateList colorStateList) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.T(colorStateList);
        }
        this.f1740e.getClass();
        f();
    }

    public void setRippleColorResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.T(A.a.D(fVar.f3275e0, i2));
            this.f1740e.getClass();
            f();
        }
    }

    @Override // F0.v
    public void setShapeAppearanceModel(F0.k kVar) {
        this.f1740e.setShapeAppearanceModel(kVar);
    }

    public void setShowMotionSpec(p018l0.b bVar) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3265U = bVar;
        }
    }

    public void setShowMotionSpecResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.f3265U = p018l0.b.a(fVar.f3275e0, i2);
        }
    }

    @Override // android.widget.TextView
    public void setSingleLine(boolean z2) {
        if (!z2) {
            throw new UnsupportedOperationException("Chip does not support multi-line text");
        }
        super.setSingleLine(z2);
    }

    @Override // android.widget.TextView
    public final void setText(CharSequence charSequence, TextView.BufferType bufferType) {
        f fVar = this.f1740e;
        if (fVar == null) {
            return;
        }
        if (charSequence == null) {
            charSequence = "";
        }
        super.setText(fVar.f3246C0 ? null : charSequence, bufferType);
        f fVar2 = this.f1740e;
        if (fVar2 == null || TextUtils.equals(fVar2.f3249E, charSequence)) {
            return;
        }
        fVar2.f3249E = charSequence;
        fVar2.f3280k0.f3575d = true;
        fVar2.invalidateSelf();
        fVar2.y();
    }

    public void setTextAppearance(C0.d dVar) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.U(dVar);
        }
        h();
    }

    public void setTextAppearanceResource(int i2) {
        setTextAppearance(getContext(), i2);
    }

    public void setTextEndPadding(float f) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3271a0 == f) {
            return;
        }
        fVar.f3271a0 = f;
        fVar.invalidateSelf();
        fVar.y();
    }

    public void setTextEndPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            float dimension = fVar.f3275e0.getResources().getDimension(i2);
            if (fVar.f3271a0 != dimension) {
                fVar.f3271a0 = dimension;
                fVar.invalidateSelf();
                fVar.y();
            }
        }
    }

    @Override // android.widget.TextView
    public final void setTextSize(int i2, float f) {
        super.setTextSize(i2, f);
        f fVar = this.f1740e;
        if (fVar != null) {
            float fApplyDimension = TypedValue.applyDimension(i2, f, getResources().getDisplayMetrics());
            i iVar = fVar.f3280k0;
            C0.d dVar = iVar.f;
            if (dVar != null) {
                dVar.f74k = fApplyDimension;
                iVar.f3573a.setTextSize(fApplyDimension);
                fVar.y();
                fVar.invalidateSelf();
            }
        }
        h();
    }

    public void setTextStartPadding(float f) {
        f fVar = this.f1740e;
        if (fVar == null || fVar.f3270Z == f) {
            return;
        }
        fVar.f3270Z = f;
        fVar.invalidateSelf();
        fVar.y();
    }

    public void setTextStartPaddingResource(int i2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            float dimension = fVar.f3275e0.getResources().getDimension(i2);
            if (fVar.f3270Z != dimension) {
                fVar.f3270Z = dimension;
                fVar.invalidateSelf();
                fVar.y();
            }
        }
    }

    public void setCloseIconVisible(boolean z2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.Q(z2);
        }
        e();
    }

    public void setCheckedIconVisible(boolean z2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.D(z2);
        }
    }

    public void setChipIconVisible(boolean z2) {
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.I(z2);
        }
    }

    @Override // android.widget.TextView
    public final void setCompoundDrawablesRelativeWithIntrinsicBounds(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        if (drawable != null) {
            throw new UnsupportedOperationException("Please set start drawable using R.attr#chipIcon.");
        }
        if (drawable3 == null) {
            super.setCompoundDrawablesRelativeWithIntrinsicBounds(drawable, drawable2, drawable3, drawable4);
            return;
        }
        throw new UnsupportedOperationException("Please set end drawable using R.attr#closeIcon.");
    }

    @Override // android.widget.TextView
    public final void setCompoundDrawablesWithIntrinsicBounds(Drawable drawable, Drawable drawable2, Drawable drawable3, Drawable drawable4) {
        if (drawable != null) {
            throw new UnsupportedOperationException("Please set left drawable using R.attr#chipIcon.");
        }
        if (drawable3 == null) {
            super.setCompoundDrawablesWithIntrinsicBounds(drawable, drawable2, drawable3, drawable4);
            return;
        }
        throw new UnsupportedOperationException("Please set right drawable using R.attr#closeIcon.");
    }

    @Override // android.widget.TextView
    public final void setTextAppearance(Context context, int i2) {
        super.setTextAppearance(context, i2);
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.U(new C0.d(fVar.f3275e0, i2));
        }
        h();
    }

    @Override // android.widget.TextView
    public void setTextAppearance(int i2) {
        super.setTextAppearance(i2);
        f fVar = this.f1740e;
        if (fVar != null) {
            fVar.U(new C0.d(fVar.f3275e0, i2));
        }
        h();
    }
}
