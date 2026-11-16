package p013j;

import I0.x;
import android.content.Context;
import android.graphics.Rect;
import android.graphics.drawable.Drawable;
import android.util.AttributeSet;
import android.view.ViewTreeObserver;
import android.widget.ListAdapter;
import com.fortid.cryptowallet.R;
import p011i.ViewTreeObserverOnGlobalLayoutListenerC0110d;

/* JADX INFO: loaded from: classes.dex */
public final class N extends F0 implements P {

    /* JADX INFO: renamed from: C, reason: collision with root package name */
    public CharSequence f2645C;

    /* JADX INFO: renamed from: D, reason: collision with root package name */
    public L f2646D;

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public final Rect f2647E;
    public int F;

    /* JADX INFO: renamed from: G, reason: collision with root package name */
    public final /* synthetic */ Q f2648G;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public N(Q q2, Context context, AttributeSet attributeSet) {
        super(context, attributeSet, R.attr.spinnerStyle);
        this.f2648G = q2;
        this.f2647E = new Rect();
        this.f2610o = q2;
        this.f2620y = true;
        this.f2621z.setFocusable(true);
        this.f2611p = new x(1, this);
    }

    @Override // p013j.P
    public final CharSequence a() {
        return this.f2645C;
    }

    @Override // p013j.P
    public final void f(int i2, int i3) {
        ViewTreeObserver viewTreeObserver;
        B b = this.f2621z;
        boolean zIsShowing = b.isShowing();
        s();
        this.f2621z.setInputMethodMode(2);
        h();
        C0148s0 c0148s0 = this.f2600c;
        c0148s0.setChoiceMode(1);
        c0148s0.setTextDirection(i2);
        c0148s0.setTextAlignment(i3);
        Q q2 = this.f2648G;
        int selectedItemPosition = q2.getSelectedItemPosition();
        C0148s0 c0148s1 = this.f2600c;
        if (b.isShowing() && c0148s1 != null) {
            c0148s1.setListSelectionHidden(false);
            c0148s1.setSelection(selectedItemPosition);
            if (c0148s1.getChoiceMode() != 0) {
                c0148s1.setItemChecked(selectedItemPosition, true);
            }
        }
        if (zIsShowing || (viewTreeObserver = q2.getViewTreeObserver()) == null) {
            return;
        }
        ViewTreeObserverOnGlobalLayoutListenerC0110d viewTreeObserverOnGlobalLayoutListenerC0110d = new ViewTreeObserverOnGlobalLayoutListenerC0110d(3, this);
        viewTreeObserver.addOnGlobalLayoutListener(viewTreeObserverOnGlobalLayoutListenerC0110d);
        this.f2621z.setOnDismissListener(new M(this, viewTreeObserverOnGlobalLayoutListenerC0110d));
    }

    @Override // p013j.P
    public final void g(CharSequence charSequence) {
        this.f2645C = charSequence;
    }

    @Override // p013j.F0, p013j.P
    public final void n(ListAdapter listAdapter) {
        super.n(listAdapter);
        this.f2646D = (L) listAdapter;
    }

    @Override // p013j.P
    public final void o(int i2) {
        this.F = i2;
    }

    public final void s() {
        int i2;
        B b = this.f2621z;
        Drawable background = b.getBackground();
        Q q2 = this.f2648G;
        if (background != null) {
            background.getPadding(q2.f2659h);
            boolean z2 = i1.f2732a;
            int layoutDirection = q2.getLayoutDirection();
            Rect rect = q2.f2659h;
            i2 = layoutDirection == 1 ? rect.right : -rect.left;
        } else {
            Rect rect2 = q2.f2659h;
            rect2.right = 0;
            rect2.left = 0;
            i2 = 0;
        }
        int paddingLeft = q2.getPaddingLeft();
        int paddingRight = q2.getPaddingRight();
        int width = q2.getWidth();
        int i3 = q2.g;
        if (i3 == -2) {
            int iA = q2.a(this.f2646D, b.getBackground());
            int i4 = q2.getContext().getResources().getDisplayMetrics().widthPixels;
            Rect rect3 = q2.f2659h;
            int i5 = (i4 - rect3.left) - rect3.right;
            if (iA > i5) {
                iA = i5;
            }
            r(Math.max(iA, (width - paddingLeft) - paddingRight));
        } else if (i3 == -1) {
            r((width - paddingLeft) - paddingRight);
        } else {
            r(i3);
        }
        boolean z3 = i1.f2732a;
        this.f = q2.getLayoutDirection() == 1 ? (((width - paddingRight) - this.f2602e) - this.F) + i2 : paddingLeft + this.F + i2;
    }
}
