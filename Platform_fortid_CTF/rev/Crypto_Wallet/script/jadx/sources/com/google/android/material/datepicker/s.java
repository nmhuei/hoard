package com.google.android.material.datepicker;

import Z.D;
import Z.M;
import Z.a0;
import android.view.ContextThemeWrapper;
import android.view.LayoutInflater;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import com.fortid.cryptowallet.R;
import java.util.Calendar;

/* JADX INFO: loaded from: classes.dex */
public final class s extends D {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final b f1823c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final C.g f1824d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final int f1825e;

    public s(ContextThemeWrapper contextThemeWrapper, b bVar, C.g gVar) {
        o oVar = bVar.g;
        o oVar2 = bVar.f1760j;
        if (oVar.g.compareTo(oVar2.g) > 0) {
            throw new IllegalArgumentException("firstPage cannot be after currentPage");
        }
        if (oVar2.g.compareTo(bVar.f1758h.g) > 0) {
            throw new IllegalArgumentException("currentPage cannot be after lastPage");
        }
        this.f1825e = (contextThemeWrapper.getResources().getDimensionPixelSize(R.dimen.mtrl_calendar_day_height) * p.f1816d) + (m.K(contextThemeWrapper, android.R.attr.windowFullscreen) ? contextThemeWrapper.getResources().getDimensionPixelSize(R.dimen.mtrl_calendar_day_height) : 0);
        this.f1823c = bVar;
        this.f1824d = gVar;
        if (this.f650a.a()) {
            throw new IllegalStateException("Cannot change whether this adapter has stable IDs while the adapter has registered observers.");
        }
        this.b = true;
    }

    @Override // Z.D
    public final int a() {
        return this.f1823c.f1763m;
    }

    @Override // Z.D
    public final long b(int i2) {
        Calendar calendarA = w.a(this.f1823c.g.g);
        calendarA.add(2, i2);
        calendarA.set(5, 1);
        Calendar calendarA2 = w.a(calendarA);
        calendarA2.get(2);
        calendarA2.get(1);
        calendarA2.getMaximum(7);
        calendarA2.getActualMaximum(5);
        calendarA2.getTimeInMillis();
        return calendarA2.getTimeInMillis();
    }

    @Override // Z.D
    public final void c(a0 a0Var, int i2) {
        r rVar = (r) a0Var;
        b bVar = this.f1823c;
        Calendar calendarA = w.a(bVar.g.g);
        calendarA.add(2, i2);
        o oVar = new o(calendarA);
        rVar.f1821t.setText(oVar.c());
        MaterialCalendarGridView materialCalendarGridView = (MaterialCalendarGridView) rVar.f1822u.findViewById(R.id.month_grid);
        if (materialCalendarGridView.a() == null || !oVar.equals(materialCalendarGridView.a().f1818a)) {
            new p(oVar, bVar);
            throw null;
        }
        materialCalendarGridView.invalidate();
        materialCalendarGridView.a().getClass();
        throw null;
    }

    @Override // Z.D
    public final a0 d(ViewGroup viewGroup) {
        LinearLayout linearLayout = (LinearLayout) LayoutInflater.from(viewGroup.getContext()).inflate(R.layout.mtrl_calendar_month_labeled, viewGroup, false);
        if (!m.K(viewGroup.getContext(), android.R.attr.windowFullscreen)) {
            return new r(linearLayout, false);
        }
        linearLayout.setLayoutParams(new M(-1, this.f1825e));
        return new r(linearLayout, true);
    }
}
