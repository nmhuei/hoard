package androidx.fragment.app;

import android.app.Dialog;
import android.content.DialogInterface;

/* JADX INFO: renamed from: androidx.fragment.app.j, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class DialogInterfaceOnCancelListenerC0068j implements DialogInterface.OnCancelListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ DialogInterfaceOnCancelListenerC0071m f1360a;

    public DialogInterfaceOnCancelListenerC0068j(DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m) {
        this.f1360a = dialogInterfaceOnCancelListenerC0071m;
    }

    @Override // android.content.DialogInterface.OnCancelListener
    public final void onCancel(DialogInterface dialogInterface) {
        DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m = this.f1360a;
        Dialog dialog = dialogInterfaceOnCancelListenerC0071m.f1372c0;
        if (dialog != null) {
            dialogInterfaceOnCancelListenerC0071m.onCancel(dialog);
        }
    }
}
