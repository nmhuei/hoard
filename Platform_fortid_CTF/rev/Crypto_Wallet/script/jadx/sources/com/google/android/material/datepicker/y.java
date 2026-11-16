package com.google.android.material.datepicker;

import Z.D;
import Z.a0;
import android.content.Context;
import android.view.LayoutInflater;
import android.view.ViewGroup;
import android.widget.TextView;
import com.fortid.cryptowallet.R;
import java.util.Locale;

/* JADX INFO: loaded from: classes.dex */
public final class y extends D {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final k f1829c;

    public y(k kVar) {
        this.f1829c = kVar;
    }

    @Override // Z.D
    public final int a() {
        return this.f1829c.f1775V.f1762l;
    }

    @Override // Z.D
    public final void c(a0 a0Var, int i2) {
        k kVar = this.f1829c;
        int i3 = kVar.f1775V.g.f1811i + i2;
        String str = String.format(Locale.getDefault(), "%d", Integer.valueOf(i3));
        TextView textView = ((x) a0Var).f1828t;
        textView.setText(str);
        Context context = textView.getContext();
        textView.setContentDescription(w.b().get(1) == i3 ? String.format(context.getString(R.string.mtrl_picker_navigate_to_current_year_description), Integer.valueOf(i3)) : String.format(context.getString(R.string.mtrl_picker_navigate_to_year_description), Integer.valueOf(i3)));
        c cVar = kVar.f1778Y;
        if (w.b().get(1) == i3) {
            F0.e eVar = cVar.b;
        } else {
            F0.e eVar2 = cVar.f1764a;
        }
        throw null;
    }

    @Override // Z.D
    public final a0 d(ViewGroup viewGroup) {
        return new x((TextView) LayoutInflater.from(viewGroup.getContext()).inflate(R.layout.mtrl_calendar_year, viewGroup, false));
    }
}
