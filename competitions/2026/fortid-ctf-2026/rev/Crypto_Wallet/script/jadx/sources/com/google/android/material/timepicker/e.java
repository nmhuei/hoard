package com.google.android.material.timepicker;

import F0.j;
import K.J;
import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.os.Handler;
import android.util.AttributeSet;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import androidx.constraintlayout.widget.ConstraintLayout;
import com.fortid.cryptowallet.R;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public abstract class e extends ConstraintLayout {

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final G0.f f1970p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public int f1971q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final F0.g f1972r;

    public e(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, R.attr.materialClockStyle);
        LayoutInflater.from(context).inflate(R.layout.material_radial_view_group, this);
        F0.g gVar = new F0.g();
        this.f1972r = gVar;
        F0.h hVar = new F0.h(0.5f);
        j jVarE = gVar.f105a.f91a.e();
        jVarE.f128e = hVar;
        jVarE.f = hVar;
        jVarE.g = hVar;
        jVarE.f129h = hVar;
        gVar.setShapeAppearanceModel(jVarE.a());
        this.f1972r.l(ColorStateList.valueOf(-1));
        F0.g gVar2 = this.f1972r;
        WeakHashMap weakHashMap = J.f401a;
        setBackground(gVar2);
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(attributeSet, p016k0.a.f2856v, R.attr.materialClockStyle, 0);
        this.f1971q = typedArrayObtainStyledAttributes.getDimensionPixelSize(0, 0);
        this.f1970p = new G0.f(9, this);
        typedArrayObtainStyledAttributes.recycle();
    }

    @Override // android.view.ViewGroup
    public final void addView(View view, int i2, ViewGroup.LayoutParams layoutParams) {
        super.addView(view, i2, layoutParams);
        if (view.getId() == -1) {
            WeakHashMap weakHashMap = J.f401a;
            view.setId(View.generateViewId());
        }
        Handler handler = getHandler();
        if (handler != null) {
            G0.f fVar = this.f1970p;
            handler.removeCallbacks(fVar);
            handler.post(fVar);
        }
    }

    public abstract void f();

    @Override // android.view.View
    public final void onFinishInflate() {
        super.onFinishInflate();
        f();
    }

    @Override // androidx.constraintlayout.widget.ConstraintLayout, android.view.ViewGroup
    public final void onViewRemoved(View view) {
        super.onViewRemoved(view);
        Handler handler = getHandler();
        if (handler != null) {
            G0.f fVar = this.f1970p;
            handler.removeCallbacks(fVar);
            handler.post(fVar);
        }
    }

    @Override // android.view.View
    public final void setBackgroundColor(int i2) {
        this.f1972r.l(ColorStateList.valueOf(i2));
    }
}
