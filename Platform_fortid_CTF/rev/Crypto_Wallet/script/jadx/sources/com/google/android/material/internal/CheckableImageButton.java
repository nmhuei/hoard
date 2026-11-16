package com.google.android.material.internal;

import H0.f;
import K.J;
import android.R;
import android.content.Context;
import android.os.Parcelable;
import android.util.AttributeSet;
import android.view.View;
import android.widget.Checkable;
import p013j.C0159y;
import p044z0.a;

/* JADX INFO: loaded from: classes.dex */
public class CheckableImageButton extends C0159y implements Checkable {
    public static final int[] g = {R.attr.state_checked};

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public boolean f1831d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public boolean f1832e;
    public boolean f;

    public CheckableImageButton(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, com.fortid.cryptowallet.R.attr.imageButtonStyle);
        this.f1832e = true;
        this.f = true;
        J.l(this, new f(3, this));
    }

    @Override // android.widget.Checkable
    public final boolean isChecked() {
        return this.f1831d;
    }

    @Override // android.widget.ImageView, android.view.View
    public final int[] onCreateDrawableState(int i2) {
        return this.f1831d ? View.mergeDrawableStates(super.onCreateDrawableState(i2 + 1), g) : super.onCreateDrawableState(i2);
    }

    @Override // android.view.View
    public final void onRestoreInstanceState(Parcelable parcelable) {
        if (!(parcelable instanceof a)) {
            super.onRestoreInstanceState(parcelable);
            return;
        }
        a aVar = (a) parcelable;
        super.onRestoreInstanceState(aVar.g);
        setChecked(aVar.f3503i);
    }

    @Override // android.view.View
    public final Parcelable onSaveInstanceState() {
        a aVar = new a(super.onSaveInstanceState());
        aVar.f3503i = this.f1831d;
        return aVar;
    }

    public void setCheckable(boolean z2) {
        if (this.f1832e != z2) {
            this.f1832e = z2;
            sendAccessibilityEvent(0);
        }
    }

    @Override // android.widget.Checkable
    public void setChecked(boolean z2) {
        if (!this.f1832e || this.f1831d == z2) {
            return;
        }
        this.f1831d = z2;
        refreshDrawableState();
        sendAccessibilityEvent(2048);
    }

    public void setPressable(boolean z2) {
        this.f = z2;
    }

    @Override // android.view.View
    public void setPressed(boolean z2) {
        if (this.f) {
            super.setPressed(z2);
        }
    }

    @Override // android.widget.Checkable
    public final void toggle() {
        setChecked(!this.f1831d);
    }
}
