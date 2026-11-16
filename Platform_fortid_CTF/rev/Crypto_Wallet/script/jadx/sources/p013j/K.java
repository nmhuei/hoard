package p013j;

import H.k;
import android.content.DialogInterface;
import android.graphics.drawable.Drawable;
import android.util.Log;
import android.widget.ListAdapter;
import androidx.appcompat.app.AlertController$RecycleListView;
import p006e.C0098b;
import p006e.DialogInterfaceC0102f;

/* JADX INFO: loaded from: classes.dex */
public final class K implements P, DialogInterface.OnClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public DialogInterfaceC0102f f2633a;
    public L b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public CharSequence f2634c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ Q f2635d;

    public K(Q q2) {
        this.f2635d = q2;
    }

    @Override // p013j.P
    public final CharSequence a() {
        return this.f2634c;
    }

    @Override // p013j.P
    public final boolean b() {
        DialogInterfaceC0102f dialogInterfaceC0102f = this.f2633a;
        if (dialogInterfaceC0102f != null) {
            return dialogInterfaceC0102f.isShowing();
        }
        return false;
    }

    @Override // p013j.P
    public final void c(int i2) {
        Log.e("AppCompatSpinner", "Cannot set horizontal offset for MODE_DIALOG, ignoring");
    }

    @Override // p013j.P
    public final int d() {
        return 0;
    }

    @Override // p013j.P
    public final void dismiss() {
        DialogInterfaceC0102f dialogInterfaceC0102f = this.f2633a;
        if (dialogInterfaceC0102f != null) {
            dialogInterfaceC0102f.dismiss();
            this.f2633a = null;
        }
    }

    @Override // p013j.P
    public final void f(int i2, int i3) {
        if (this.b == null) {
            return;
        }
        Q q2 = this.f2635d;
        k kVar = new k(q2.getPopupContext());
        CharSequence charSequence = this.f2634c;
        C0098b c0098b = (C0098b) kVar.b;
        if (charSequence != null) {
            c0098b.f2123d = charSequence;
        }
        L l2 = this.b;
        int selectedItemPosition = q2.getSelectedItemPosition();
        c0098b.g = l2;
        c0098b.f2125h = this;
        c0098b.f2127j = selectedItemPosition;
        c0098b.f2126i = true;
        DialogInterfaceC0102f dialogInterfaceC0102fA = kVar.a();
        this.f2633a = dialogInterfaceC0102fA;
        AlertController$RecycleListView alertController$RecycleListView = dialogInterfaceC0102fA.f.f2132e;
        alertController$RecycleListView.setTextDirection(i2);
        alertController$RecycleListView.setTextAlignment(i3);
        this.f2633a.show();
    }

    @Override // p013j.P
    public final void g(CharSequence charSequence) {
        this.f2634c = charSequence;
    }

    @Override // p013j.P
    public final int i() {
        return 0;
    }

    @Override // p013j.P
    public final void k(Drawable drawable) {
        Log.e("AppCompatSpinner", "Cannot set popup background for MODE_DIALOG, ignoring");
    }

    @Override // p013j.P
    public final void l(int i2) {
        Log.e("AppCompatSpinner", "Cannot set vertical offset for MODE_DIALOG, ignoring");
    }

    @Override // p013j.P
    public final Drawable m() {
        return null;
    }

    @Override // p013j.P
    public final void n(ListAdapter listAdapter) {
        this.b = (L) listAdapter;
    }

    @Override // p013j.P
    public final void o(int i2) {
        Log.e("AppCompatSpinner", "Cannot set horizontal (original) offset for MODE_DIALOG, ignoring");
    }

    @Override // android.content.DialogInterface.OnClickListener
    public final void onClick(DialogInterface dialogInterface, int i2) {
        Q q2 = this.f2635d;
        q2.setSelection(i2);
        if (q2.getOnItemClickListener() != null) {
            q2.performItemClick(null, i2, this.b.getItemId(i2));
        }
        dismiss();
    }
}
