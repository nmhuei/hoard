package com.google.android.material.datepicker;

import Z.L;
import android.view.View;
import androidx.recyclerview.widget.LinearLayoutManager;
import java.util.Calendar;

/* JADX INFO: loaded from: classes.dex */
public final class f implements View.OnClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f1767a;
    public final /* synthetic */ s b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ k f1768c;

    public /* synthetic */ f(k kVar, s sVar, int i2) {
        this.f1767a = i2;
        this.f1768c = kVar;
        this.b = sVar;
    }

    @Override // android.view.View.OnClickListener
    public final void onClick(View view) {
        switch (this.f1767a) {
            case 0:
                k kVar = this.f1768c;
                int iK0 = ((LinearLayoutManager) kVar.f1780a0.getLayoutManager()).K0() - 1;
                if (iK0 >= 0) {
                    Calendar calendarA = w.a(this.b.f1823c.g.g);
                    calendarA.add(2, iK0);
                    kVar.H(new o(calendarA));
                }
                break;
            default:
                k kVar2 = this.f1768c;
                LinearLayoutManager linearLayoutManager = (LinearLayoutManager) kVar2.f1780a0.getLayoutManager();
                View viewM0 = linearLayoutManager.M0(0, linearLayoutManager.v(), false);
                int iH = (viewM0 == null ? -1 : L.H(viewM0)) + 1;
                if (iH < kVar2.f1780a0.getAdapter().a()) {
                    Calendar calendarA2 = w.a(this.b.f1823c.g.g);
                    calendarA2.add(2, iH);
                    kVar2.H(new o(calendarA2));
                }
                break;
        }
    }
}
