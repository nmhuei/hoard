package androidx.appcompat.view.menu;

import android.content.Context;
import android.content.res.Configuration;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.graphics.drawable.Drawable;
import android.os.Parcelable;
import android.text.TextUtils;
import android.util.AttributeSet;
import android.view.MotionEvent;
import android.view.View;
import android.widget.Button;
import p004d.a;
import p011i.AbstractC0109c;
import p011i.C0108b;
import p011i.l;
import p011i.m;
import p011i.o;
import p011i.z;
import p013j.C0117c0;
import p013j.InterfaceC0134l;
import p013j.e1;

/* JADX INFO: loaded from: classes.dex */
public class ActionMenuItemView extends C0117c0 implements z, View.OnClickListener, InterfaceC0134l {

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public o f980h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public CharSequence f981i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public Drawable f982j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public l f983k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public C0108b f984l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public AbstractC0109c f985m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f986n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f987o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final int f988p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f989q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final int f990r;

    public ActionMenuItemView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, 0);
        Resources resources = context.getResources();
        this.f986n = h();
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, a.f1978c, 0, 0);
        this.f988p = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, 0);
        typedArrayObtainStyledAttributes.recycle();
        this.f990r = (int) ((resources.getDisplayMetrics().density * 32.0f) + 0.5f);
        setOnClickListener(this);
        this.f989q = -1;
        setSaveEnabled(false);
    }

    @Override // p013j.InterfaceC0134l
    public final boolean a() {
        return !TextUtils.isEmpty(getText()) && this.f980h.getIcon() == null;
    }

    @Override // p013j.InterfaceC0134l
    public final boolean b() {
        return !TextUtils.isEmpty(getText());
    }

    @Override // p011i.z
    public final void c(o oVar) {
        this.f980h = oVar;
        setIcon(oVar.getIcon());
        setTitle(oVar.getTitleCondensed());
        setId(oVar.f2535a);
        setVisibility(oVar.isVisible() ? 0 : 8);
        setEnabled(oVar.isEnabled());
        if (oVar.hasSubMenu() && this.f984l == null) {
            this.f984l = new C0108b(this);
        }
    }

    @Override // android.widget.TextView, android.view.View
    public CharSequence getAccessibilityClassName() {
        return Button.class.getName();
    }

    @Override // p011i.z
    public o getItemData() {
        return this.f980h;
    }

    public final boolean h() {
        Configuration configuration = getContext().getResources().getConfiguration();
        int i2 = configuration.screenWidthDp;
        return i2 >= 480 || (i2 >= 640 && configuration.screenHeightDp >= 480) || configuration.orientation == 2;
    }

    public final void i() {
        boolean z2 = true;
        boolean z3 = !TextUtils.isEmpty(this.f981i);
        if (this.f982j != null && ((this.f980h.f2556y & 4) != 4 || (!this.f986n && !this.f987o))) {
            z2 = false;
        }
        boolean z4 = z3 & z2;
        setText(z4 ? this.f981i : null);
        CharSequence charSequence = this.f980h.f2548q;
        if (TextUtils.isEmpty(charSequence)) {
            setContentDescription(z4 ? null : this.f980h.f2538e);
        } else {
            setContentDescription(charSequence);
        }
        CharSequence charSequence2 = this.f980h.f2549r;
        if (TextUtils.isEmpty(charSequence2)) {
            e1.a(this, z4 ? null : this.f980h.f2538e);
        } else {
            e1.a(this, charSequence2);
        }
    }

    @Override // android.view.View.OnClickListener
    public final void onClick(View view) {
        l lVar = this.f983k;
        if (lVar != null) {
            lVar.b(this.f980h);
        }
    }

    @Override // android.widget.TextView, android.view.View
    public final void onConfigurationChanged(Configuration configuration) {
        super.onConfigurationChanged(configuration);
        this.f986n = h();
        i();
    }

    @Override // p013j.C0117c0, android.widget.TextView, android.view.View
    public final void onMeasure(int i2, int i3) {
        int i4;
        boolean zIsEmpty = TextUtils.isEmpty(getText());
        if (!zIsEmpty && (i4 = this.f989q) >= 0) {
            super.setPadding(i4, getPaddingTop(), getPaddingRight(), getPaddingBottom());
        }
        super.onMeasure(i2, i3);
        int mode = View.MeasureSpec.getMode(i2);
        int size = View.MeasureSpec.getSize(i2);
        int measuredWidth = getMeasuredWidth();
        int i5 = this.f988p;
        int iMin = mode == Integer.MIN_VALUE ? Math.min(size, i5) : i5;
        if (mode != 1073741824 && i5 > 0 && measuredWidth < iMin) {
            super.onMeasure(View.MeasureSpec.makeMeasureSpec(iMin, 1073741824), i3);
        }
        if (!zIsEmpty || this.f982j == null) {
            return;
        }
        super.setPadding((getMeasuredWidth() - this.f982j.getBounds().width()) / 2, getPaddingTop(), getPaddingRight(), getPaddingBottom());
    }

    @Override // android.widget.TextView, android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        super.onRestoreInstanceState(null);
    }

    @Override // android.widget.TextView, android.view.View
    public final boolean onTouchEvent(MotionEvent motionEvent) {
        C0108b c0108b;
        if (this.f980h.hasSubMenu() && (c0108b = this.f984l) != null && c0108b.onTouch(this, motionEvent)) {
            return true;
        }
        return super.onTouchEvent(motionEvent);
    }

    public void setCheckable(boolean z2) {
    }

    public void setChecked(boolean z2) {
    }

    public void setExpandedFormat(boolean z2) {
        if (this.f987o != z2) {
            this.f987o = z2;
            o oVar = this.f980h;
            if (oVar != null) {
                m mVar = oVar.f2545n;
                mVar.f2516k = true;
                mVar.p(true);
            }
        }
    }

    public void setIcon(Drawable drawable) {
        this.f982j = drawable;
        if (drawable != null) {
            int intrinsicWidth = drawable.getIntrinsicWidth();
            int intrinsicHeight = drawable.getIntrinsicHeight();
            int i2 = this.f990r;
            if (intrinsicWidth > i2) {
                intrinsicHeight = (int) (intrinsicHeight * (i2 / intrinsicWidth));
                intrinsicWidth = i2;
            }
            if (intrinsicHeight > i2) {
                intrinsicWidth = (int) (intrinsicWidth * (i2 / intrinsicHeight));
            } else {
                i2 = intrinsicHeight;
            }
            drawable.setBounds(0, 0, intrinsicWidth, i2);
        }
        setCompoundDrawables(drawable, null, null, null);
        i();
    }

    public void setItemInvoker(l lVar) {
        this.f983k = lVar;
    }

    @Override // android.widget.TextView, android.view.View
    public final void setPadding(int i2, int i3, int i4, int i5) {
        this.f989q = i2;
        super.setPadding(i2, i3, i4, i5);
    }

    public void setPopupCallback(AbstractC0109c abstractC0109c) {
        this.f985m = abstractC0109c;
    }

    public void setTitle(CharSequence charSequence) {
        this.f981i = charSequence;
        i();
    }
}
