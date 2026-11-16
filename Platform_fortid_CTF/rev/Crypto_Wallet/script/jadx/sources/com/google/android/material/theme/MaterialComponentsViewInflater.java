package com.google.android.material.theme;

import B0.a;
import I0.z;
import android.content.Context;
import android.content.res.Resources;
import android.content.res.TypedArray;
import android.util.AttributeSet;
import com.fortid.cryptowallet.R;
import com.google.android.material.button.MaterialButton;
import p006e.C;
import p013j.C0117c0;
import p013j.C0140o;
import p013j.C0144q;
import p013j.D;
import p013j.r;
import p033t0.c;
import p044z0.k;

/* JADX INFO: loaded from: classes.dex */
public class MaterialComponentsViewInflater extends C {
    @Override // p006e.C
    public final C0140o a(Context context, AttributeSet attributeSet) {
        return new z(context, attributeSet);
    }

    @Override // p006e.C
    public final C0144q b(Context context, AttributeSet attributeSet) {
        return new MaterialButton(context, attributeSet);
    }

    @Override // p006e.C
    public final r c(Context context, AttributeSet attributeSet) {
        return new c(context, attributeSet);
    }

    @Override // p006e.C
    public final D d(Context context, AttributeSet attributeSet) {
        a aVar = new a(K0.a.a(context, attributeSet, R.attr.radioButtonStyle, R.style.Widget_MaterialComponents_CompoundButton_RadioButton), attributeSet);
        Context context2 = aVar.getContext();
        TypedArray typedArrayF = k.f(context2, attributeSet, p016k0.a.f2851q, R.attr.radioButtonStyle, R.style.Widget_MaterialComponents_CompoundButton_RadioButton, new int[0]);
        if (typedArrayF.hasValue(0)) {
            aVar.setButtonTintList(A.a.F(context2, typedArrayF, 0));
        }
        aVar.f = typedArrayF.getBoolean(1, false);
        typedArrayF.recycle();
        return aVar;
    }

    @Override // p006e.C
    public final C0117c0 e(Context context, AttributeSet attributeSet) {
        J0.a aVar = new J0.a(K0.a.a(context, attributeSet, android.R.attr.textViewStyle, 0), attributeSet, android.R.attr.textViewStyle);
        Context context2 = aVar.getContext();
        if (A.a.k0(context2, R.attr.textAppearanceLineHeightEnabled, true)) {
            Resources.Theme theme = context2.getTheme();
            int[] iArr = p016k0.a.f2854t;
            TypedArray typedArrayObtainStyledAttributes = theme.obtainStyledAttributes(attributeSet, iArr, android.R.attr.textViewStyle, 0);
            int iH = J0.a.h(context2, typedArrayObtainStyledAttributes, 1, 2);
            typedArrayObtainStyledAttributes.recycle();
            if (iH == -1) {
                TypedArray typedArrayObtainStyledAttributes2 = theme.obtainStyledAttributes(attributeSet, iArr, android.R.attr.textViewStyle, 0);
                int resourceId = typedArrayObtainStyledAttributes2.getResourceId(0, -1);
                typedArrayObtainStyledAttributes2.recycle();
                if (resourceId != -1) {
                    TypedArray typedArrayObtainStyledAttributes3 = theme.obtainStyledAttributes(resourceId, p016k0.a.f2853s);
                    int iH2 = J0.a.h(aVar.getContext(), typedArrayObtainStyledAttributes3, 1, 2);
                    typedArrayObtainStyledAttributes3.recycle();
                    if (iH2 >= 0) {
                        aVar.setLineHeight(iH2);
                    }
                }
            }
        }
        return aVar;
    }
}
