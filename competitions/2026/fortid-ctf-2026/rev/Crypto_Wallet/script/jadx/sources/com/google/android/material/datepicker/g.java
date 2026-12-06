package com.google.android.material.datepicker;

import Z.X;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class g extends LinearLayoutManager {

    /* JADX INFO: renamed from: E, reason: collision with root package name */
    public final /* synthetic */ int f1769E;
    public final /* synthetic */ k F;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public g(k kVar, int i2, int i3) {
        super(i2);
        this.F = kVar;
        this.f1769E = i3;
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager
    public final void A0(X x2, int[] iArr) {
        int i2 = this.f1769E;
        k kVar = this.F;
        if (i2 == 0) {
            iArr[0] = kVar.f1780a0.getWidth();
            iArr[1] = kVar.f1780a0.getWidth();
        } else {
            iArr[0] = kVar.f1780a0.getHeight();
            iArr[1] = kVar.f1780a0.getHeight();
        }
    }

    @Override // androidx.recyclerview.widget.LinearLayoutManager, Z.L
    public final void x0(RecyclerView recyclerView, int i2) {
        u uVar = new u(recyclerView.getContext());
        uVar.f859a = i2;
        y0(uVar);
    }
}
