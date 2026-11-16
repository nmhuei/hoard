package p013j;

import A.a;
import N.j;
import P.e;
import android.annotation.SuppressLint;
import android.content.Context;
import android.content.res.ColorStateList;
import android.graphics.PorterDuff;
import android.graphics.drawable.Drawable;
import android.text.InputFilter;
import android.util.AttributeSet;
import android.view.ActionMode;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;
import android.widget.Button;

/* JADX INFO: renamed from: j.q, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public class C0144q extends Button {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0142p f2770a;
    public final Y b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public C0157x f2771c;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public C0144q(Context context, AttributeSet attributeSet, int i2) {
        super(context, attributeSet, i2);
        S0.a(context);
        R0.a(this, getContext());
        C0142p c0142p = new C0142p(this);
        this.f2770a = c0142p;
        c0142p.d(attributeSet, i2);
        Y y2 = new Y(this);
        this.b = y2;
        y2.f(attributeSet, i2);
        y2.b();
        getEmojiTextViewHelper().a(attributeSet, i2);
    }

    private C0157x getEmojiTextViewHelper() {
        if (this.f2771c == null) {
            this.f2771c = new C0157x(this);
        }
        return this.f2771c;
    }

    @Override // android.widget.TextView, android.view.View
    public final void drawableStateChanged() {
        super.drawableStateChanged();
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            c0142p.a();
        }
        Y y2 = this.b;
        if (y2 != null) {
            y2.b();
        }
    }

    @Override // android.widget.TextView
    public int getAutoSizeMaxTextSize() {
        if (i1.f2733c) {
            return super.getAutoSizeMaxTextSize();
        }
        Y y2 = this.b;
        if (y2 != null) {
            return Math.round(y2.f2682i.f2724e);
        }
        return -1;
    }

    @Override // android.widget.TextView
    public int getAutoSizeMinTextSize() {
        if (i1.f2733c) {
            return super.getAutoSizeMinTextSize();
        }
        Y y2 = this.b;
        if (y2 != null) {
            return Math.round(y2.f2682i.f2723d);
        }
        return -1;
    }

    @Override // android.widget.TextView
    public int getAutoSizeStepGranularity() {
        if (i1.f2733c) {
            return super.getAutoSizeStepGranularity();
        }
        Y y2 = this.b;
        if (y2 != null) {
            return Math.round(y2.f2682i.f2722c);
        }
        return -1;
    }

    @Override // android.widget.TextView
    public int[] getAutoSizeTextAvailableSizes() {
        if (i1.f2733c) {
            return super.getAutoSizeTextAvailableSizes();
        }
        Y y2 = this.b;
        return y2 != null ? y2.f2682i.f : new int[0];
    }

    @Override // android.widget.TextView
    @SuppressLint({"WrongConstant"})
    public int getAutoSizeTextType() {
        if (i1.f2733c) {
            return super.getAutoSizeTextType() == 1 ? 1 : 0;
        }
        Y y2 = this.b;
        if (y2 != null) {
            return y2.f2682i.f2721a;
        }
        return 0;
    }

    @Override // android.widget.TextView
    public ActionMode.Callback getCustomSelectionActionModeCallback() {
        ActionMode.Callback customSelectionActionModeCallback = super.getCustomSelectionActionModeCallback();
        return customSelectionActionModeCallback instanceof j ? ((j) customSelectionActionModeCallback).f532a : customSelectionActionModeCallback;
    }

    public ColorStateList getSupportBackgroundTintList() {
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            return c0142p.b();
        }
        return null;
    }

    public PorterDuff.Mode getSupportBackgroundTintMode() {
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            return c0142p.c();
        }
        return null;
    }

    public ColorStateList getSupportCompoundDrawablesTintList() {
        return this.b.d();
    }

    public PorterDuff.Mode getSupportCompoundDrawablesTintMode() {
        return this.b.e();
    }

    @Override // android.view.View
    public void onInitializeAccessibilityEvent(AccessibilityEvent accessibilityEvent) {
        super.onInitializeAccessibilityEvent(accessibilityEvent);
        accessibilityEvent.setClassName(Button.class.getName());
    }

    @Override // android.view.View
    public void onInitializeAccessibilityNodeInfo(AccessibilityNodeInfo accessibilityNodeInfo) {
        super.onInitializeAccessibilityNodeInfo(accessibilityNodeInfo);
        accessibilityNodeInfo.setClassName(Button.class.getName());
    }

    @Override // android.widget.TextView, android.view.View
    public void onLayout(boolean z2, int i2, int i3, int i4, int i5) {
        super.onLayout(z2, i2, i3, i4, i5);
        Y y2 = this.b;
        if (y2 == null || i1.f2733c) {
            return;
        }
        y2.f2682i.a();
    }

    @Override // android.widget.TextView
    public void onTextChanged(CharSequence charSequence, int i2, int i3, int i4) {
        super.onTextChanged(charSequence, i2, i3, i4);
        Y y2 = this.b;
        if (y2 == null || i1.f2733c) {
            return;
        }
        C0127h0 c0127h0 = y2.f2682i;
        if (c0127h0.f()) {
            c0127h0.a();
        }
    }

    @Override // android.widget.TextView
    public void setAllCaps(boolean z2) {
        super.setAllCaps(z2);
        getEmojiTextViewHelper().b(z2);
    }

    @Override // android.widget.TextView
    public final void setAutoSizeTextTypeUniformWithConfiguration(int i2, int i3, int i4, int i5) {
        if (i1.f2733c) {
            super.setAutoSizeTextTypeUniformWithConfiguration(i2, i3, i4, i5);
            return;
        }
        Y y2 = this.b;
        if (y2 != null) {
            y2.i(i2, i3, i4, i5);
        }
    }

    @Override // android.widget.TextView
    public final void setAutoSizeTextTypeUniformWithPresetSizes(int[] iArr, int i2) {
        if (i1.f2733c) {
            super.setAutoSizeTextTypeUniformWithPresetSizes(iArr, i2);
            return;
        }
        Y y2 = this.b;
        if (y2 != null) {
            y2.j(iArr, i2);
        }
    }

    @Override // android.widget.TextView
    public void setAutoSizeTextTypeWithDefaults(int i2) {
        if (i1.f2733c) {
            super.setAutoSizeTextTypeWithDefaults(i2);
            return;
        }
        Y y2 = this.b;
        if (y2 != null) {
            y2.k(i2);
        }
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            c0142p.e();
        }
    }

    @Override // android.view.View
    public void setBackgroundResource(int i2) {
        super.setBackgroundResource(i2);
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            c0142p.f(i2);
        }
    }

    @Override // android.widget.TextView
    public void setCustomSelectionActionModeCallback(ActionMode.Callback callback) {
        super.setCustomSelectionActionModeCallback(a.z0(callback, this));
    }

    public void setEmojiCompatEnabled(boolean z2) {
        getEmojiTextViewHelper().c(z2);
    }

    @Override // android.widget.TextView
    public void setFilters(InputFilter[] inputFilterArr) {
        super.setFilters(((e) getEmojiTextViewHelper().b.b).u(inputFilterArr));
    }

    public void setSupportAllCaps(boolean z2) {
        Y y2 = this.b;
        if (y2 != null) {
            y2.f2677a.setAllCaps(z2);
        }
    }

    public void setSupportBackgroundTintList(ColorStateList colorStateList) {
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            c0142p.h(colorStateList);
        }
    }

    public void setSupportBackgroundTintMode(PorterDuff.Mode mode) {
        C0142p c0142p = this.f2770a;
        if (c0142p != null) {
            c0142p.i(mode);
        }
    }

    public void setSupportCompoundDrawablesTintList(ColorStateList colorStateList) {
        Y y2 = this.b;
        y2.l(colorStateList);
        y2.b();
    }

    public void setSupportCompoundDrawablesTintMode(PorterDuff.Mode mode) {
        Y y2 = this.b;
        y2.m(mode);
        y2.b();
    }

    @Override // android.widget.TextView
    public final void setTextAppearance(Context context, int i2) {
        super.setTextAppearance(context, i2);
        Y y2 = this.b;
        if (y2 != null) {
            y2.g(context, i2);
        }
    }

    @Override // android.widget.TextView
    public final void setTextSize(int i2, float f) {
        boolean z2 = i1.f2733c;
        if (z2) {
            super.setTextSize(i2, f);
            return;
        }
        Y y2 = this.b;
        if (y2 == null || z2) {
            return;
        }
        C0127h0 c0127h0 = y2.f2682i;
        if (c0127h0.f()) {
            return;
        }
        c0127h0.g(i2, f);
    }
}
