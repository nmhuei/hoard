package p013j;

import K.C0018j;
import P.e;
import android.R;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.PorterDuff;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.util.Log;
import android.view.MotionEvent;
import android.view.View;
import android.view.ViewGroup;
import android.view.ViewTreeObserver;
import android.widget.ArrayAdapter;
import android.widget.ListAdapter;
import android.widget.Spinner;
import android.widget.SpinnerAdapter;
import android.widget.ThemedSpinnerAdapter;
import p004d.a;
import p009h.c;
import p011i.ViewTreeObserverOnGlobalLayoutListenerC0110d;

/* JADX INFO: loaded from: classes.dex */
public final class Q extends Spinner {

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public static final int[] f2654i = {R.attr.spinnerMode};

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final C0142p f2655a;
    public final Context b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final I f2656c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public SpinnerAdapter f2657d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final boolean f2658e;
    public final P f;
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final Rect f2659h;

    /* JADX WARN: Code duplicated, block: B:26:0x0067 A[DONT_INVERT] */
    /* JADX WARN: Code duplicated, block: B:28:0x006a  */
    /* JADX WARN: Code duplicated, block: B:29:0x009d  */
    /* JADX WARN: Code duplicated, block: B:32:0x00b0  */
    /* JADX WARN: Code duplicated, block: B:35:0x00ca  */
    /* JADX WARN: Code duplicated, block: B:39:0x00d7  */
    public Q(Context context, AttributeSet attributeSet) throws Throwable {
        TypedArray typedArrayObtainStyledAttributes;
        CharSequence[] textArray;
        SpinnerAdapter spinnerAdapter;
        super(context, attributeSet, com.fortid.cryptowallet.R.attr.spinnerStyle);
        this.f2659h = new Rect();
        R0.a(this, getContext());
        int[] iArr = a.f1994u;
        C0018j c0018jQ = C0018j.q(context, attributeSet, iArr, com.fortid.cryptowallet.R.attr.spinnerStyle);
        this.f2655a = new C0142p(this);
        TypedArray typedArray = (TypedArray) c0018jQ.f460c;
        int resourceId = typedArray.getResourceId(4, 0);
        if (resourceId != 0) {
            this.b = new c(context, resourceId);
        } else {
            this.b = context;
        }
        int i2 = -1;
        TypedArray typedArray2 = null;
        try {
            typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, f2654i, com.fortid.cryptowallet.R.attr.spinnerStyle, 0);
            try {
                try {
                    if (typedArrayObtainStyledAttributes.hasValue(0)) {
                        i2 = typedArrayObtainStyledAttributes.getInt(0, 0);
                    }
                } catch (Exception e2) {
                    e = e2;
                    Log.i("AppCompatSpinner", "Could not read android:spinnerMode", e);
                    if (typedArrayObtainStyledAttributes != null) {
                    }
                    if (i2 != 0) {
                        K k2 = new K(this);
                        this.f = k2;
                        k2.f2634c = typedArray.getString(2);
                    } else if (i2 == 1) {
                        N n2 = new N(this, this.b, attributeSet);
                        C0018j c0018jQ2 = C0018j.q(this.b, attributeSet, iArr, com.fortid.cryptowallet.R.attr.spinnerStyle);
                        this.g = ((TypedArray) c0018jQ2.f460c).getLayoutDimension(3, -2);
                        n2.k(c0018jQ2.h(1));
                        n2.f2645C = typedArray.getString(2);
                        c0018jQ2.s();
                        this.f = n2;
                        this.f2656c = new I(this, this, n2);
                    }
                    textArray = typedArray.getTextArray(0);
                    if (textArray != null) {
                        ArrayAdapter arrayAdapter = new ArrayAdapter(context, R.layout.simple_spinner_item, textArray);
                        arrayAdapter.setDropDownViewResource(com.fortid.cryptowallet.R.layout.support_simple_spinner_dropdown_item);
                        setAdapter((SpinnerAdapter) arrayAdapter);
                    }
                    c0018jQ.s();
                    this.f2658e = true;
                    spinnerAdapter = this.f2657d;
                    if (spinnerAdapter != null) {
                        setAdapter(spinnerAdapter);
                        this.f2657d = null;
                    }
                    this.f2655a.d(attributeSet, com.fortid.cryptowallet.R.attr.spinnerStyle);
                }
            } catch (Throwable th) {
                th = th;
                typedArray2 = typedArrayObtainStyledAttributes;
                if (typedArray2 != null) {
                    typedArray2.recycle();
                }
                throw th;
            }
        } catch (Exception e3) {
            e = e3;
            typedArrayObtainStyledAttributes = null;
        } catch (Throwable th2) {
            th = th2;
            if (typedArray2 != null) {
                typedArray2.recycle();
            }
            throw th;
        }
        typedArrayObtainStyledAttributes.recycle();
        if (i2 != 0) {
            K k3 = new K(this);
            this.f = k3;
            k3.f2634c = typedArray.getString(2);
        } else if (i2 == 1) {
            N n3 = new N(this, this.b, attributeSet);
            C0018j c0018jQ3 = C0018j.q(this.b, attributeSet, iArr, com.fortid.cryptowallet.R.attr.spinnerStyle);
            this.g = ((TypedArray) c0018jQ3.f460c).getLayoutDimension(3, -2);
            n3.k(c0018jQ3.h(1));
            n3.f2645C = typedArray.getString(2);
            c0018jQ3.s();
            this.f = n3;
            this.f2656c = new I(this, this, n3);
        }
        textArray = typedArray.getTextArray(0);
        if (textArray != null) {
            ArrayAdapter arrayAdapter2 = new ArrayAdapter(context, R.layout.simple_spinner_item, textArray);
            arrayAdapter2.setDropDownViewResource(com.fortid.cryptowallet.R.layout.support_simple_spinner_dropdown_item);
            setAdapter((SpinnerAdapter) arrayAdapter2);
        }
        c0018jQ.s();
        this.f2658e = true;
        spinnerAdapter = this.f2657d;
        if (spinnerAdapter != null) {
            setAdapter(spinnerAdapter);
            this.f2657d = null;
        }
        this.f2655a.d(attributeSet, com.fortid.cryptowallet.R.attr.spinnerStyle);
    }

    public final int a(SpinnerAdapter spinnerAdapter, Drawable drawable) {
        int i2 = 0;
        if (spinnerAdapter == null) {
            return 0;
        }
        int iMakeMeasureSpec = View.MeasureSpec.makeMeasureSpec(getMeasuredWidth(), 0);
        int iMakeMeasureSpec2 = View.MeasureSpec.makeMeasureSpec(getMeasuredHeight(), 0);
        int iMax = Math.max(0, getSelectedItemPosition());
        int iMin = Math.min(spinnerAdapter.getCount(), iMax + 15);
        View view = null;
        int iMax2 = 0;
        for (int iMax3 = Math.max(0, iMax - (15 - (iMin - iMax))); iMax3 < iMin; iMax3++) {
            int itemViewType = spinnerAdapter.getItemViewType(iMax3);
            if (itemViewType != i2) {
                view = null;
                i2 = itemViewType;
            }
            view = spinnerAdapter.getView(iMax3, view, this);
            if (view.getLayoutParams() == null) {
                view.setLayoutParams(new ViewGroup.LayoutParams(-2, -2));
            }
            view.measure(iMakeMeasureSpec, iMakeMeasureSpec2);
            iMax2 = Math.max(iMax2, view.getMeasuredWidth());
        }
        if (drawable == null) {
            return iMax2;
        }
        Rect rect = this.f2659h;
        drawable.getPadding(rect);
        return iMax2 + rect.left + rect.right;
    }

    @Override // android.view.ViewGroup, android.view.View
    public final void drawableStateChanged() {
        super.drawableStateChanged();
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            c0142p.a();
        }
    }

    @Override // android.widget.Spinner
    public int getDropDownHorizontalOffset() {
        P p2 = this.f;
        return p2 != null ? p2.d() : super.getDropDownHorizontalOffset();
    }

    @Override // android.widget.Spinner
    public int getDropDownVerticalOffset() {
        P p2 = this.f;
        return p2 != null ? p2.i() : super.getDropDownVerticalOffset();
    }

    @Override // android.widget.Spinner
    public int getDropDownWidth() {
        return this.f != null ? this.g : super.getDropDownWidth();
    }

    public final P getInternalPopup() {
        return this.f;
    }

    @Override // android.widget.Spinner
    public Drawable getPopupBackground() {
        P p2 = this.f;
        return p2 != null ? p2.m() : super.getPopupBackground();
    }

    @Override // android.widget.Spinner
    public Context getPopupContext() {
        return this.b;
    }

    @Override // android.widget.Spinner
    public CharSequence getPrompt() {
        P p2 = this.f;
        return p2 != null ? p2.a() : super.getPrompt();
    }

    public ColorStateList getSupportBackgroundTintList() {
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            return c0142p.b();
        }
        return null;
    }

    public PorterDuff.Mode getSupportBackgroundTintMode() {
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            return c0142p.c();
        }
        return null;
    }

    @Override // android.widget.Spinner, android.widget.AdapterView, android.view.ViewGroup, android.view.View
    public final void onDetachedFromWindow() {
        super.onDetachedFromWindow();
        P p2 = this.f;
        if (p2 == null || !p2.b()) {
            return;
        }
        p2.dismiss();
    }

    @Override // android.widget.Spinner, android.widget.AbsSpinner, android.view.View
    public final void onMeasure(int i2, int i3) {
        super.onMeasure(i2, i3);
        if (this.f == null || View.MeasureSpec.getMode(i2) != Integer.MIN_VALUE) {
            return;
        }
        setMeasuredDimension(Math.min(Math.max(getMeasuredWidth(), a(getAdapter(), getBackground())), View.MeasureSpec.getSize(i2)), getMeasuredHeight());
    }

    @Override // android.widget.Spinner, android.widget.AbsSpinner, android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        ViewTreeObserver viewTreeObserver;
        O o2 = (O) parcelable;
        super.onRestoreInstanceState(o2.getSuperState());
        if (!o2.g || (viewTreeObserver = getViewTreeObserver()) == null) {
            return;
        }
        viewTreeObserver.addOnGlobalLayoutListener(new ViewTreeObserverOnGlobalLayoutListenerC0110d(2, this));
    }

    @Override // android.widget.Spinner, android.widget.AbsSpinner, android.view.View
    public final Parcelable onSaveInstanceState() {
        O o2 = new O(super.onSaveInstanceState());
        P p2 = this.f;
        o2.g = p2 != null && p2.b();
        return o2;
    }

    @Override // android.widget.Spinner, android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        I i2 = this.f2656c;
        if (i2 == null || !i2.onTouch(this, motionEvent)) {
            return super.onTouchEvent(motionEvent);
        }
        return true;
    }

    @Override // android.widget.Spinner, android.view.View
    public final boolean performClick() {
        P p2 = this.f;
        if (p2 == null) {
            return super.performClick();
        }
        if (p2.b()) {
            return true;
        }
        this.f.f(getTextDirection(), getTextAlignment());
        return true;
    }

    @Override // android.view.View
    public void setBackgroundDrawable(Drawable drawable) {
        super.setBackgroundDrawable(drawable);
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            c0142p.e();
        }
    }

    @Override // android.view.View
    public void setBackgroundResource(int i2) {
        super.setBackgroundResource(i2);
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            c0142p.f(i2);
        }
    }

    @Override // android.widget.Spinner
    public void setDropDownHorizontalOffset(int i2) {
        P p2 = this.f;
        if (p2 == null) {
            super.setDropDownHorizontalOffset(i2);
        } else {
            p2.o(i2);
            p2.c(i2);
        }
    }

    @Override // android.widget.Spinner
    public void setDropDownVerticalOffset(int i2) {
        P p2 = this.f;
        if (p2 != null) {
            p2.l(i2);
        } else {
            super.setDropDownVerticalOffset(i2);
        }
    }

    @Override // android.widget.Spinner
    public void setDropDownWidth(int i2) {
        if (this.f != null) {
            this.g = i2;
        } else {
            super.setDropDownWidth(i2);
        }
    }

    @Override // android.widget.Spinner
    public void setPopupBackgroundDrawable(Drawable drawable) {
        P p2 = this.f;
        if (p2 != null) {
            p2.k(drawable);
        } else {
            super.setPopupBackgroundDrawable(drawable);
        }
    }

    @Override // android.widget.Spinner
    public void setPopupBackgroundResource(int i2) {
        setPopupBackgroundDrawable(e.s(getPopupContext(), i2));
    }

    @Override // android.widget.Spinner
    public void setPrompt(CharSequence charSequence) {
        P p2 = this.f;
        if (p2 != null) {
            p2.g(charSequence);
        } else {
            super.setPrompt(charSequence);
        }
    }

    public void setSupportBackgroundTintList(ColorStateList colorStateList) {
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            c0142p.h(colorStateList);
        }
    }

    public void setSupportBackgroundTintMode(PorterDuff.Mode mode) {
        C0142p c0142p = this.f2655a;
        if (c0142p != null) {
            c0142p.i(mode);
        }
    }

    @Override // android.widget.AdapterView
    public void setAdapter(SpinnerAdapter spinnerAdapter) {
        if (!this.f2658e) {
            this.f2657d = spinnerAdapter;
            return;
        }
        super.setAdapter(spinnerAdapter);
        P p2 = this.f;
        if (p2 != null) {
            Context context = this.b;
            if (context == null) {
                context = getContext();
            }
            Resources.Theme theme = context.getTheme();
            L l2 = new L();
            l2.f2638a = spinnerAdapter;
            if (spinnerAdapter instanceof ListAdapter) {
                l2.b = (ListAdapter) spinnerAdapter;
            }
            if (theme != null && (spinnerAdapter instanceof ThemedSpinnerAdapter)) {
                J.a((ThemedSpinnerAdapter) spinnerAdapter, theme);
            }
            p2.n(l2);
        }
    }
}
