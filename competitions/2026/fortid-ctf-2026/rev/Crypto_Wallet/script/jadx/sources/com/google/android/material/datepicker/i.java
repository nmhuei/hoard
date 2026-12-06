package com.google.android.material.datepicker;

import Z.L;
import Z.O;
import android.icu.text.DateFormat;
import android.icu.text.DisplayContext;
import android.icu.util.TimeZone;
import android.view.View;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import com.google.android.material.button.MaterialButton;
import java.util.Calendar;
import java.util.Date;
import java.util.Locale;
import java.util.concurrent.atomic.AtomicReference;

/* JADX INFO: loaded from: classes.dex */
public final class i extends O {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ s f1771a;
    public final /* synthetic */ MaterialButton b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ k f1772c;

    public i(k kVar, s sVar, MaterialButton materialButton) {
        this.f1772c = kVar;
        this.f1771a = sVar;
        this.b = materialButton;
    }

    @Override // Z.O
    public final void a(RecyclerView recyclerView, int i2) {
        if (i2 == 0) {
            recyclerView.announceForAccessibility(this.b.getText());
        }
    }

    @Override // Z.O
    public final void b(RecyclerView recyclerView, int i2, int i3) {
        int iK0;
        k kVar = this.f1772c;
        if (i2 < 0) {
            LinearLayoutManager linearLayoutManager = (LinearLayoutManager) kVar.f1780a0.getLayoutManager();
            View viewM0 = linearLayoutManager.M0(0, linearLayoutManager.v(), false);
            iK0 = viewM0 == null ? -1 : L.H(viewM0);
        } else {
            iK0 = ((LinearLayoutManager) kVar.f1780a0.getLayoutManager()).K0();
        }
        b bVar = this.f1771a.f1823c;
        Calendar calendarA = w.a(bVar.g.g);
        calendarA.add(2, iK0);
        kVar.f1776W = new o(calendarA);
        Calendar calendarA2 = w.a(bVar.g.g);
        calendarA2.add(2, iK0);
        calendarA2.set(5, 1);
        Calendar calendarA3 = w.a(calendarA2);
        calendarA3.get(2);
        calendarA3.get(1);
        calendarA3.getMaximum(7);
        calendarA3.getActualMaximum(5);
        calendarA3.getTimeInMillis();
        long timeInMillis = calendarA3.getTimeInMillis();
        Locale locale = Locale.getDefault();
        AtomicReference atomicReference = w.f1827a;
        DateFormat instanceForSkeleton = DateFormat.getInstanceForSkeleton("yMMMM", locale);
        instanceForSkeleton.setTimeZone(TimeZone.getTimeZone("UTC"));
        instanceForSkeleton.setContext(DisplayContext.CAPITALIZATION_FOR_STANDALONE);
        this.b.setText(instanceForSkeleton.format(new Date(timeInMillis)));
    }
}
