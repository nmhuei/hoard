package p013j;

import android.view.View;
import android.widget.AdapterView;

/* JADX INFO: renamed from: j.y0, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0160y0 implements AdapterView.OnItemSelectedListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ F0 f2822a;

    public C0160y0(F0 f2) {
        this.f2822a = f2;
    }

    @Override // android.widget.AdapterView.OnItemSelectedListener
    public final void onItemSelected(AdapterView adapterView, View view, int i2, long j2) {
        C0148s0 c0148s0;
        if (i2 == -1 || (c0148s0 = this.f2822a.f2600c) == null) {
            return;
        }
        c0148s0.setListSelectionHidden(false);
    }

    @Override // android.widget.AdapterView.OnItemSelectedListener
    public final void onNothingSelected(AdapterView adapterView) {
    }
}
