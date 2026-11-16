package p013j;

import android.database.DataSetObserver;

/* JADX INFO: loaded from: classes.dex */
public final class C0 extends DataSetObserver {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ F0 f2590a;

    public C0(F0 f2) {
        this.f2590a = f2;
    }

    @Override // android.database.DataSetObserver
    public final void onChanged() {
        F0 f2 = this.f2590a;
        if (f2.f2621z.isShowing()) {
            f2.h();
        }
    }

    @Override // android.database.DataSetObserver
    public final void onInvalidated() {
        this.f2590a.dismiss();
    }
}
