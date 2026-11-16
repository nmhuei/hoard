package com.google.android.material.internal;

import android.content.Context;
import android.util.AttributeSet;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import p011i.A;
import p011i.m;

/* JADX INFO: loaded from: classes.dex */
public class NavigationMenuView extends RecyclerView implements A {
    public NavigationMenuView(Context context, AttributeSet attributeSet) {
        super(context, attributeSet, 0);
        setLayoutManager(new LinearLayoutManager(1));
    }

    @Override // p011i.A
    public final void a(m mVar) {
    }

    public int getWindowAnimations() {
        return 0;
    }
}
