package com.google.android.material.datepicker;

import Z.I;
import androidx.recyclerview.widget.GridLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

/* JADX INFO: loaded from: classes.dex */
public final class h extends I {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ k f1770a;

    public h(k kVar) {
        this.f1770a = kVar;
        w.c(null);
        w.c(null);
    }

    @Override // Z.I
    public final void a(RecyclerView recyclerView) {
        if ((recyclerView.getAdapter() instanceof y) && (recyclerView.getLayoutManager() instanceof GridLayoutManager)) {
            this.f1770a.getClass();
            throw null;
        }
    }
}
