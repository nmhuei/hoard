package com.google.android.material.datepicker;

import android.view.View;
import android.widget.AdapterView;

/* JADX INFO: loaded from: classes.dex */
public final class q implements AdapterView.OnItemClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ MaterialCalendarGridView f1820a;
    public final /* synthetic */ s b;

    public q(s sVar, MaterialCalendarGridView materialCalendarGridView) {
        this.b = sVar;
        this.f1820a = materialCalendarGridView;
    }

    @Override // android.widget.AdapterView.OnItemClickListener
    public final void onItemClick(AdapterView adapterView, View view, int i2, long j2) {
        MaterialCalendarGridView materialCalendarGridView = this.f1820a;
        p pVarA = materialCalendarGridView.a();
        if (i2 < pVarA.a() || i2 > pVarA.c()) {
            return;
        }
        if (materialCalendarGridView.a().getItem(i2).longValue() >= ((k) this.b.f1824d.b).f1775V.f1759i.g) {
            throw null;
        }
    }
}
