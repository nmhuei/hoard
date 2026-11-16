package p033t0;

import B.o;
import I0.m;
import K.C0018j;
import K0.a;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.Canvas;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.drawable.AnimatedStateListDrawable;
import android.graphics.drawable.AnimatedVectorDrawable;
import android.graphics.drawable.Drawable;
import android.graphics.drawable.LayerDrawable;
import android.os.Build;
import android.os.Parcelable;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.view.View;
import android.view.accessibility.AccessibilityNodeInfo;
import android.view.autofill.AutofillManager;
import android.widget.CompoundButton;
import com.fortid.cryptowallet.R;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import java.util.LinkedHashSet;
import p007e0.b;
import p007e0.d;
import p007e0.e;
import p007e0.f;
import p013j.r;
import p044z0.k;

/* JADX INFO: loaded from: classes.dex */
public final class c extends r {

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final LinkedHashSet f3183e;
    public final LinkedHashSet f;
    public ColorStateList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public boolean f3184h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public boolean f3185i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public boolean f3186j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public CharSequence f3187k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public Drawable f3188l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public Drawable f3189m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f3190n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public ColorStateList f3191o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public ColorStateList f3192p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public PorterDuff.Mode f3193q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public int f3194r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public int[] f3195s;

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public boolean f3196t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public CharSequence f3197u;

    /* JADX INFO: renamed from: v, reason: collision with root package name */
    public CompoundButton.OnCheckedChangeListener f3198v;

    /* JADX INFO: renamed from: w, reason: collision with root package name */
    public final f f3199w;

    /* JADX INFO: renamed from: x, reason: collision with root package name */
    public final a f3200x;

    /* JADX INFO: renamed from: y, reason: collision with root package name */
    public static final int[] f3181y = {R.attr.state_indeterminate};

    /* JADX INFO: renamed from: z, reason: collision with root package name */
    public static final int[] f3182z = {R.attr.state_error};

    /* JADX INFO: renamed from: A, reason: collision with root package name */
    public static final int[][] f3179A = {new int[]{android.R.attr.state_enabled, R.attr.state_error}, new int[]{android.R.attr.state_enabled, android.R.attr.state_checked}, new int[]{android.R.attr.state_enabled, -16842912}, new int[]{-16842910, android.R.attr.state_checked}, new int[]{-16842910, -16842912}};

    /* JADX INFO: renamed from: B, reason: collision with root package name */
    public static final int f3180B = Resources.getSystem().getIdentifier("btn_check_material_anim", "drawable", "android");

    public c(Context context, AttributeSet attributeSet) {
        super(a.a(context, attributeSet, R.attr.checkboxStyle, R.style.Widget_MaterialComponents_CompoundButton_CheckBox), attributeSet, R.attr.checkboxStyle);
        this.f3183e = new LinkedHashSet();
        this.f = new LinkedHashSet();
        Context context2 = getContext();
        f fVar = new f(context2);
        Resources resources = context2.getResources();
        Resources.Theme theme = context2.getTheme();
        ThreadLocal threadLocal = o.f32a;
        Drawable drawable = resources.getDrawable(R.drawable.mtrl_checkbox_button_checked_unchecked, theme);
        fVar.f2256a = drawable;
        drawable.setCallback(fVar.f);
        new e(fVar.f2256a.getConstantState());
        this.f3199w = fVar;
        this.f3200x = new a(this);
        Context context3 = getContext();
        this.f3188l = getButtonDrawable();
        this.f3191o = getSuperButtonTintList();
        setSupportButtonTintList(null);
        int[] iArr = p016k0.a.f2850p;
        k.a(context3, attributeSet, R.attr.checkboxStyle, R.style.Widget_MaterialComponents_CompoundButton_CheckBox);
        k.b(context3, attributeSet, iArr, R.attr.checkboxStyle, R.style.Widget_MaterialComponents_CompoundButton_CheckBox, new int[0]);
        TypedArray typedArrayObtainStyledAttributes = context3.obtainStyledAttributes(attributeSet, iArr, R.attr.checkboxStyle, R.style.Widget_MaterialComponents_CompoundButton_CheckBox);
        C0018j c0018j = new C0018j(context3, typedArrayObtainStyledAttributes);
        this.f3189m = c0018j.h(2);
        if (this.f3188l != null && A.a.k0(context3, R.attr.isMaterial3Theme, false)) {
            int resourceId = typedArrayObtainStyledAttributes.getResourceId(0, 0);
            int resourceId2 = typedArrayObtainStyledAttributes.getResourceId(1, 0);
            if (resourceId == f3180B && resourceId2 == 0) {
                super.setButtonDrawable((Drawable) null);
                this.f3188l = P.e.s(context3, R.drawable.mtrl_checkbox_button);
                this.f3190n = true;
                if (this.f3189m == null) {
                    this.f3189m = P.e.s(context3, R.drawable.mtrl_checkbox_button_icon);
                }
            }
        }
        this.f3192p = A.a.E(context3, c0018j, 3);
        this.f3193q = k.g(typedArrayObtainStyledAttributes.getInt(4, -1), PorterDuff.Mode.SRC_IN);
        this.f3184h = typedArrayObtainStyledAttributes.getBoolean(10, false);
        this.f3185i = typedArrayObtainStyledAttributes.getBoolean(6, true);
        this.f3186j = typedArrayObtainStyledAttributes.getBoolean(9, false);
        this.f3187k = typedArrayObtainStyledAttributes.getText(8);
        if (typedArrayObtainStyledAttributes.hasValue(7)) {
            setCheckedState(typedArrayObtainStyledAttributes.getInt(7, 0));
        }
        c0018j.s();
        a();
    }

    private String getButtonStateDescription() {
        int i2 = this.f3194r;
        if (i2 == 1) {
            return getResources().getString(R.string.mtrl_checkbox_state_description_checked);
        }
        return i2 == 0 ? getResources().getString(R.string.mtrl_checkbox_state_description_unchecked) : getResources().getString(R.string.mtrl_checkbox_state_description_indeterminate);
    }

    private ColorStateList getMaterialThemeColorsTintList() {
        if (this.g == null) {
            int iE = p015k.c.e(this, R.attr.colorControlActivated);
            int iE2 = p015k.c.e(this, R.attr.colorError);
            int iE3 = p015k.c.e(this, R.attr.colorSurface);
            int iE4 = p015k.c.e(this, R.attr.colorOnSurface);
            this.g = new ColorStateList(f3179A, new int[]{p015k.c.h(iE3, iE2, 1.0f), p015k.c.h(iE3, iE, 1.0f), p015k.c.h(iE3, iE4, 0.54f), p015k.c.h(iE3, iE4, 0.38f), p015k.c.h(iE3, iE4, 0.38f)});
        }
        return this.g;
    }

    private ColorStateList getSuperButtonTintList() {
        ColorStateList colorStateList = this.f3191o;
        if (colorStateList != null) {
            return colorStateList;
        }
        return super.getButtonTintList() != null ? super.getButtonTintList() : getSupportButtonTintList();
    }

    public final void a() {
        ColorStateList colorStateList;
        ColorStateList colorStateList2;
        m mVar;
        Drawable drawableMutate = this.f3188l;
        ColorStateList colorStateList3 = this.f3191o;
        PorterDuff.Mode buttonTintMode = getButtonTintMode();
        if (drawableMutate == null) {
            drawableMutate = null;
        } else if (colorStateList3 != null) {
            drawableMutate = drawableMutate.mutate();
            if (buttonTintMode != null) {
                drawableMutate.setTintMode(buttonTintMode);
            }
        }
        this.f3188l = drawableMutate;
        Drawable drawableMutate2 = this.f3189m;
        ColorStateList colorStateList4 = this.f3192p;
        PorterDuff.Mode mode = this.f3193q;
        if (drawableMutate2 == null) {
            drawableMutate2 = null;
        } else if (colorStateList4 != null) {
            drawableMutate2 = drawableMutate2.mutate();
            if (mode != null) {
                drawableMutate2.setTintMode(mode);
            }
        }
        this.f3189m = drawableMutate2;
        if (this.f3190n) {
            f fVar = this.f3199w;
            if (fVar != null) {
                Drawable drawable = fVar.f2256a;
                a aVar = this.f3200x;
                if (drawable != null) {
                    AnimatedVectorDrawable animatedVectorDrawable = (AnimatedVectorDrawable) drawable;
                    if (aVar.f3178a == null) {
                        aVar.f3178a = new b(aVar);
                    }
                    animatedVectorDrawable.unregisterAnimationCallback(aVar.f3178a);
                }
                ArrayList arrayList = fVar.f2255e;
                d dVar = fVar.b;
                if (arrayList != null && aVar != null) {
                    arrayList.remove(aVar);
                    if (fVar.f2255e.size() == 0 && (mVar = fVar.f2254d) != null) {
                        dVar.b.removeListener(mVar);
                        fVar.f2254d = null;
                    }
                }
                Drawable drawable2 = fVar.f2256a;
                if (drawable2 != null) {
                    AnimatedVectorDrawable animatedVectorDrawable2 = (AnimatedVectorDrawable) drawable2;
                    if (aVar.f3178a == null) {
                        aVar.f3178a = new b(aVar);
                    }
                    animatedVectorDrawable2.registerAnimationCallback(aVar.f3178a);
                } else if (aVar != null) {
                    if (fVar.f2255e == null) {
                        fVar.f2255e = new ArrayList();
                    }
                    if (!fVar.f2255e.contains(aVar)) {
                        fVar.f2255e.add(aVar);
                        if (fVar.f2254d == null) {
                            fVar.f2254d = new m(3, fVar);
                        }
                        dVar.b.addListener(fVar.f2254d);
                    }
                }
            }
            Drawable drawable3 = this.f3188l;
            if ((drawable3 instanceof AnimatedStateListDrawable) && fVar != null) {
                ((AnimatedStateListDrawable) drawable3).addTransition(R.id.checked, R.id.unchecked, fVar, false);
                ((AnimatedStateListDrawable) this.f3188l).addTransition(R.id.indeterminate, R.id.unchecked, fVar, false);
            }
        }
        Drawable drawable4 = this.f3188l;
        if (drawable4 != null && (colorStateList2 = this.f3191o) != null) {
            drawable4.setTintList(colorStateList2);
        }
        Drawable drawable5 = this.f3189m;
        if (drawable5 != null && (colorStateList = this.f3192p) != null) {
            drawable5.setTintList(colorStateList);
        }
        Drawable drawable6 = this.f3188l;
        Drawable drawable7 = this.f3189m;
        if (drawable6 == null) {
            drawable6 = drawable7;
        } else if (drawable7 != null) {
            int intrinsicWidth = drawable7.getIntrinsicWidth();
            if (intrinsicWidth == -1) {
                intrinsicWidth = drawable6.getIntrinsicWidth();
            }
            int intrinsicHeight = drawable7.getIntrinsicHeight();
            if (intrinsicHeight == -1) {
                intrinsicHeight = drawable6.getIntrinsicHeight();
            }
            if (intrinsicWidth > drawable6.getIntrinsicWidth() || intrinsicHeight > drawable6.getIntrinsicHeight()) {
                float f = intrinsicWidth / intrinsicHeight;
                if (f >= drawable6.getIntrinsicWidth() / drawable6.getIntrinsicHeight()) {
                    int intrinsicWidth2 = drawable6.getIntrinsicWidth();
                    intrinsicHeight = (int) (intrinsicWidth2 / f);
                    intrinsicWidth = intrinsicWidth2;
                } else {
                    intrinsicHeight = drawable6.getIntrinsicHeight();
                    intrinsicWidth = (int) (f * intrinsicHeight);
                }
            }
            LayerDrawable layerDrawable = new LayerDrawable(new Drawable[]{drawable6, drawable7});
            layerDrawable.setLayerSize(1, intrinsicWidth, intrinsicHeight);
            layerDrawable.setLayerGravity(1, 17);
            drawable6 = layerDrawable;
        }
        super.setButtonDrawable(drawable6);
        refreshDrawableState();
    }

    @Override // android.widget.CompoundButton
    public Drawable getButtonDrawable() {
        return this.f3188l;
    }

    public Drawable getButtonIconDrawable() {
        return this.f3189m;
    }

    public ColorStateList getButtonIconTintList() {
        return this.f3192p;
    }

    public PorterDuff.Mode getButtonIconTintMode() {
        return this.f3193q;
    }

    @Override // android.widget.CompoundButton
    public ColorStateList getButtonTintList() {
        return this.f3191o;
    }

    public int getCheckedState() {
        return this.f3194r;
    }

    public CharSequence getErrorAccessibilityLabel() {
        return this.f3187k;
    }

    @Override // android.widget.CompoundButton, android.widget.Checkable
    public final boolean isChecked() {
        return this.f3194r == 1;
    }

    @Override // android.widget.TextView, android.view.View
    public final void onAttachedToWindow() {
        super.onAttachedToWindow();
        if (this.f3184h && this.f3191o == null && this.f3192p == null) {
            setUseMaterialThemeColors(true);
        }
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        int[] iArrCopyOf;
        int[] iArrOnCreateDrawableState = super.onCreateDrawableState(i2 + 2);
        if (getCheckedState() == 2) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f3181y);
        }
        if (this.f3186j) {
            View.mergeDrawableStates(iArrOnCreateDrawableState, f3182z);
        }
        for (int i3 = 0; i3 < iArrOnCreateDrawableState.length; i3++) {
            int i4 = iArrOnCreateDrawableState[i3];
            if (i4 == 16842912) {
                iArrCopyOf = iArrOnCreateDrawableState;
            } else if (i4 == 0) {
                iArrCopyOf = (int[]) iArrOnCreateDrawableState.clone();
                iArrCopyOf[i3] = 16842912;
            }
            this.f3195s = iArrCopyOf;
            return iArrOnCreateDrawableState;
        }
        iArrCopyOf = Arrays.copyOf(iArrOnCreateDrawableState, iArrOnCreateDrawableState.length + 1);
        iArrCopyOf[iArrOnCreateDrawableState.length] = 16842912;
        this.f3195s = iArrCopyOf;
        return iArrOnCreateDrawableState;
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final void onDraw(Canvas canvas) {
        Drawable buttonDrawable;
        if (!this.f3185i || !TextUtils.isEmpty(getText()) || (buttonDrawable = getButtonDrawable()) == null) {
            super.onDraw(canvas);
            return;
        }
        int width = ((getWidth() - buttonDrawable.getIntrinsicWidth()) / 2) * (k.e(this) ? -1 : 1);
        int iSave = canvas.save();
        canvas.translate(width, 0.0f);
        super.onDraw(canvas);
        canvas.restoreToCount(iSave);
        if (getBackground() != null) {
            Rect bounds = buttonDrawable.getBounds();
            getBackground().setHotspotBounds(bounds.left + width, bounds.top, bounds.right + width, bounds.bottom);
        }
    }

    @Override // android.view.View
    public final void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        if (accessibilityNodeInfo != null && this.f3186j) {
            accessibilityNodeInfo.setText(((Object) accessibilityNodeInfo.getText()) + ", " + ((Object) this.f3187k));
        }
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        if (!(parcelable instanceof b)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        b bVar = (b) parcelable;
        super.onRestoreInstanceState(bVar.getSuperState());
        setCheckedState(bVar.g);
    }

    @Override // android.widget.CompoundButton, android.widget.TextView, android.view.View
    public final Parcelable onSaveInstanceState() {
        b bVar = new b(super.onSaveInstanceState());
        bVar.g = getCheckedState();
        return bVar;
    }

    @Override // p013j.r, android.widget.CompoundButton
    public void setButtonDrawable(int i2) {
        setButtonDrawable(P.e.s(getContext(), i2));
    }

    public void setButtonIconDrawable(Drawable drawable) {
        this.f3189m = drawable;
        a();
    }

    public void setButtonIconDrawableResource(int i2) {
        setButtonIconDrawable(P.e.s(getContext(), i2));
    }

    public void setButtonIconTintList(ColorStateList colorStateList) {
        if (this.f3192p == colorStateList) {
            return;
        }
        this.f3192p = colorStateList;
        a();
    }

    public void setButtonIconTintMode(PorterDuff.Mode mode) {
        if (this.f3193q == mode) {
            return;
        }
        this.f3193q = mode;
        a();
    }

    @Override // android.widget.CompoundButton
    public void setButtonTintList(ColorStateList colorStateList) {
        if (this.f3191o == colorStateList) {
            return;
        }
        this.f3191o = colorStateList;
        a();
    }

    @Override // android.widget.CompoundButton
    public void setButtonTintMode(PorterDuff.Mode mode) {
        setSupportButtonTintMode(mode);
        a();
    }

    public void setCenterIfNoTextEnabled(boolean z2) {
        this.f3185i = z2;
    }

    @Override // android.widget.CompoundButton, android.widget.Checkable
    public void setChecked(boolean z2) {
        setCheckedState(z2 ? 1 : 0);
    }

    public void setCheckedState(int i2) {
        CompoundButton.OnCheckedChangeListener onCheckedChangeListener;
        if (this.f3194r != i2) {
            this.f3194r = i2;
            super.setChecked(i2 == 1);
            refreshDrawableState();
            if (Build.VERSION.SDK_INT >= 30 && this.f3197u == null) {
                super.setStateDescription(getButtonStateDescription());
            }
            if (this.f3196t) {
                return;
            }
            this.f3196t = true;
            LinkedHashSet linkedHashSet = this.f;
            if (linkedHashSet != null) {
                Iterator it = linkedHashSet.iterator();
                if (it.hasNext()) {
                    it.next().getClass();
                    throw new ClassCastException();
                }
            }
            if (this.f3194r != 2 && (onCheckedChangeListener = this.f3198v) != null) {
                onCheckedChangeListener.onCheckedChanged(this, isChecked());
            }
            AutofillManager autofillManager = (AutofillManager) getContext().getSystemService(AutofillManager.class);
            if (autofillManager != null) {
                autofillManager.notifyValueChanged(this);
            }
            this.f3196t = false;
        }
    }

    @Override // android.widget.TextView, android.view.View
    public void setEnabled(boolean z2) {
        super.setEnabled(z2);
    }

    public void setErrorAccessibilityLabel(CharSequence charSequence) {
        this.f3187k = charSequence;
    }

    public void setErrorAccessibilityLabelResource(int i2) {
        setErrorAccessibilityLabel(i2 != 0 ? getResources().getText(i2) : null);
    }

    public void setErrorShown(boolean z2) {
        if (this.f3186j == z2) {
            return;
        }
        this.f3186j = z2;
        refreshDrawableState();
        Iterator it = this.f3183e.iterator();
        if (it.hasNext()) {
            it.next().getClass();
            throw new ClassCastException();
        }
    }

    @Override // android.widget.CompoundButton
    public void setOnCheckedChangeListener(CompoundButton.OnCheckedChangeListener onCheckedChangeListener) {
        this.f3198v = onCheckedChangeListener;
    }

    @Override // android.widget.CompoundButton, android.view.View
    public void setStateDescription(CharSequence charSequence) {
        this.f3197u = charSequence;
        if (charSequence != null) {
            super.setStateDescription(charSequence);
        } else {
            if (Build.VERSION.SDK_INT < 30 || charSequence != null) {
                return;
            }
            super.setStateDescription(getButtonStateDescription());
        }
    }

    public void setUseMaterialThemeColors(boolean z2) {
        this.f3184h = z2;
        if (z2) {
            setButtonTintList(getMaterialThemeColorsTintList());
        } else {
            setButtonTintList(null);
        }
    }

    @Override // android.widget.CompoundButton, android.widget.Checkable
    public final void toggle() {
        setChecked(!isChecked());
    }

    @Override // p013j.r, android.widget.CompoundButton
    public void setButtonDrawable(Drawable drawable) {
        this.f3188l = drawable;
        this.f3190n = false;
        a();
    }
}
