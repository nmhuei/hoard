package com.google.android.material.datepicker;

import K.InterfaceC0023o;
import K.h0;
import android.content.Context;
import android.content.res.TypedArray;
import android.content.res.XmlResourceParser;
import android.util.Xml;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import androidx.constraintlayout.widget.ConstraintLayout;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class l implements InterfaceC0023o {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Object f1785a;
    public int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public int f1786c;

    public l(View view) {
        this.f1785a = view;
    }

    @Override // K.InterfaceC0023o
    public h0 b(View view, h0 h0Var) {
        int i2 = h0Var.f456a.f(7).b;
        View view2 = (View) this.f1785a;
        int i3 = this.b;
        if (i3 >= 0) {
            view2.getLayoutParams().height = i3 + i2;
            view2.setLayoutParams(view2.getLayoutParams());
        }
        view2.setPadding(view2.getPaddingLeft(), this.f1786c + i2, view2.getPaddingRight(), view2.getPaddingBottom());
        return h0Var;
    }

    public l(Context context, XmlResourceParser xmlResourceParser) {
        this.f1785a = new ArrayList();
        this.f1786c = -1;
        TypedArray typedArrayObtainStyledAttributes = context.obtainStyledAttributes(Xml.asAttributeSet(xmlResourceParser), p036v.q.g);
        int indexCount = typedArrayObtainStyledAttributes.getIndexCount();
        for (int i2 = 0; i2 < indexCount; i2++) {
            int index = typedArrayObtainStyledAttributes.getIndex(i2);
            if (index == 0) {
                this.b = typedArrayObtainStyledAttributes.getResourceId(index, this.b);
            } else if (index == 1) {
                int resourceId = typedArrayObtainStyledAttributes.getResourceId(index, this.f1786c);
                this.f1786c = resourceId;
                String resourceTypeName = context.getResources().getResourceTypeName(resourceId);
                context.getResources().getResourceName(resourceId);
                if ("layout".equals(resourceTypeName)) {
                    new p036v.m().b((ConstraintLayout) LayoutInflater.from(context).inflate(resourceId, (ViewGroup) null));
                }
            }
        }
        typedArrayObtainStyledAttributes.recycle();
    }

    public l(View view, int i2, int i3) {
        this.b = i2;
        this.f1785a = view;
        this.f1786c = i3;
    }
}
