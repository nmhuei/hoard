package p006e;

import android.content.DialogInterface;
import android.view.View;
import android.widget.AdapterView;

/* JADX INFO: renamed from: e.a, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class C0097a implements AdapterView.OnItemClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ C0101e f2120a;
    public final /* synthetic */ C0098b b;

    public C0097a(C0098b c0098b, C0101e c0101e) {
        this.b = c0098b;
        this.f2120a = c0101e;
    }

    @Override // android.widget.AdapterView.OnItemClickListener
    public final void onItemClick(AdapterView adapterView, View view, int i2, long j2) {
        C0098b c0098b = this.b;
        DialogInterface.OnClickListener onClickListener = c0098b.f2125h;
        C0101e c0101e = this.f2120a;
        onClickListener.onClick(c0101e.b, i2);
        if (c0098b.f2126i) {
            return;
        }
        c0101e.b.dismiss();
    }
}
