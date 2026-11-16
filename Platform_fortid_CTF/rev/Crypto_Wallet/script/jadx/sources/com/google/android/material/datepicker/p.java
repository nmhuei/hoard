package com.google.android.material.datepicker;

import android.content.Context;
import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.BaseAdapter;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import java.util.Calendar;

/* JADX INFO: loaded from: classes.dex */
public final class p extends BaseAdapter {

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public static final int f1816d = w.c(null).getMaximum(4);

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public static final int f1817e = (w.c(null).getMaximum(7) + w.c(null).getMaximum(5)) - 1;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final o f1818a;
    public c b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final b f1819c;

    public p(o oVar, b bVar) {
        this.f1818a = oVar;
        this.f1819c = bVar;
        throw null;
    }

    public final int a() {
        int firstDayOfWeek = this.f1819c.f1761k;
        o oVar = this.f1818a;
        Calendar calendar = oVar.g;
        int i2 = calendar.get(7);
        if (firstDayOfWeek <= 0) {
            firstDayOfWeek = calendar.getFirstDayOfWeek();
        }
        int i3 = i2 - firstDayOfWeek;
        return i3 < 0 ? i3 + oVar.f1812j : i3;
    }

    @Override // android.widget.Adapter
    /* JADX INFO: renamed from: b, reason: merged with bridge method [inline-methods] */
    public final Long getItem(int i2) {
        if (i2 < a() || i2 > c()) {
            return null;
        }
        int iA = (i2 - a()) + 1;
        Calendar calendarA = w.a(this.f1818a.g);
        calendarA.set(5, iA);
        return Long.valueOf(calendarA.getTimeInMillis());
    }

    public final int c() {
        return (a() + this.f1818a.f1813k) - 1;
    }

    @Override // android.widget.Adapter
    public final int getCount() {
        return f1817e;
    }

    @Override // android.widget.Adapter
    public final long getItemId(int i2) {
        return i2 / this.f1818a.f1812j;
    }

    /* JADX WARN: Code duplicated, block: B:14:0x005d  */
    @Override // android.widget.Adapter
    public final View getView(int i2, View view, ViewGroup viewGroup) {
        Context context = viewGroup.getContext();
        if (this.b == null) {
            this.b = new c(context);
        }
        TextView textView = (TextView) view;
        if (view == null) {
            textView = (TextView) LayoutInflater.from(viewGroup.getContext()).inflate(R.layout.mtrl_calendar_day, viewGroup, false);
        }
        int iA = i2 - a();
        if (iA >= 0) {
            o oVar = this.f1818a;
            if (iA >= oVar.f1813k) {
                textView.setVisibility(8);
                textView.setEnabled(false);
            } else {
                textView.setTag(oVar);
                textView.setText(String.format(textView.getResources().getConfiguration().locale, "%d", Integer.valueOf(iA + 1)));
                textView.setVisibility(0);
                textView.setEnabled(true);
            }
        } else {
            textView.setVisibility(8);
            textView.setEnabled(false);
        }
        if (getItem(i2) == null || textView == null) {
            return textView;
        }
        textView.getContext();
        w.b().getTimeInMillis();
        throw null;
    }

    @Override // android.widget.BaseAdapter, android.widget.Adapter
    public final boolean hasStableIds() {
        return true;
    }
}
