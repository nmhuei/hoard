package I0;

import android.text.Editable;

/* JADX INFO: loaded from: classes.dex */
public final class o extends p044z0.j {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ s f326a;

    public o(s sVar) {
        this.f326a = sVar;
    }

    @Override // android.text.TextWatcher
    public final void afterTextChanged(Editable editable) {
        this.f326a.b().a();
    }

    @Override // p044z0.j, android.text.TextWatcher
    public final void beforeTextChanged(CharSequence charSequence, int i2, int i3, int i4) {
        this.f326a.b().b();
    }
}
