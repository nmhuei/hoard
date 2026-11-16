package com.google.android.material.datepicker;

import android.content.Context;
import android.content.res.ColorStateList;
import android.content.res.TypedArray;
import android.graphics.Paint;
import com.fortid.cryptowallet.R;

/* JADX INFO: loaded from: classes.dex */
public final class c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final F0.e f1764a;
    public final F0.e b;

    public c(Context context) {
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(A.a.n0(context, R.attr.materialCalendarStyle, k.class.getCanonicalName()).data, p016k0.a.f2847m);
        F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(4, 0));
        F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(2, 0));
        F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(3, 0));
        F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(5, 0));
        ColorStateList colorStateListF = A.a.F(context, typedArrayObtainStyledAttributes, 7);
        this.f1764a = F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(9, 0));
        F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(8, 0));
        this.b = F0.e.b(context, typedArrayObtainStyledAttributes.getResourceId(10, 0));
        new Paint().setColor(colorStateListF.getDefaultColor());
        typedArrayObtainStyledAttributes.recycle();
    }
}
