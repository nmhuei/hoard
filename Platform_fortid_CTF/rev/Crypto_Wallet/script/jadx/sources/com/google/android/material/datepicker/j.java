package com.google.android.material.datepicker;

import android.view.View;
import android.widget.Button;
import androidx.appcompat.widget.Toolbar;
import p006e.C0101e;
import p013j.Y0;

/* JADX INFO: loaded from: classes.dex */
public final class j implements View.OnClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f1773a;
    public final /* synthetic */ Object b;

    public /* synthetic */ j(int i2, Object obj) {
        this.f1773a = i2;
        this.b = obj;
    }

    @Override // android.view.View.OnClickListener
    public final void onClick(View view) {
        switch (this.f1773a) {
            case 0:
                k kVar = (k) this.b;
                int i2 = kVar.f1777X;
                if (i2 == 2) {
                    kVar.I(1);
                } else if (i2 == 1) {
                    kVar.I(2);
                }
                break;
            case 1:
                C0101e c0101e = (C0101e) this.b;
                Button button = c0101e.f;
                c0101e.f2147v.obtainMessage(1, c0101e.b).sendToTarget();
                break;
            case 2:
                ((p009h.a) this.b).a();
                break;
            default:
                Y0 y1 = ((Toolbar) this.b).f1087L;
                p011i.o oVar = y1 == null ? null : y1.b;
                if (oVar != null) {
                    oVar.collapseActionView();
                }
                break;
        }
    }
}
