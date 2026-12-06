package com.google.android.material.datepicker;

import K.C0030w;
import K.J;
import Z.a0;
import android.widget.LinearLayout;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import java.util.WeakHashMap;

/* JADX INFO: loaded from: classes.dex */
public final class r extends a0 {

    /* JADX INFO: renamed from: t, reason: collision with root package name */
    public final TextView f1821t;

    /* JADX INFO: renamed from: u, reason: collision with root package name */
    public final MaterialCalendarGridView f1822u;

    public r(LinearLayout linearLayout, boolean z2) {
        super(linearLayout);
        TextView textView = (TextView) linearLayout.findViewById(R.id.month_title);
        this.f1821t = textView;
        WeakHashMap weakHashMap = J.f401a;
        new C0030w(R.id.tag_accessibility_heading, Boolean.class, 0, 28, 2).d(textView, Boolean.TRUE);
        this.f1822u = (MaterialCalendarGridView) linearLayout.findViewById(R.id.month_grid);
        if (z2) {
            return;
        }
        textView.setVisibility(8);
    }
}
