package androidx.fragment.app;

import android.app.Dialog;
import android.content.DialogInterface;

/* JADX INFO: renamed from: androidx.fragment.app.k, reason: case insensitive filesystem */
/* JADX INFO: loaded from: classes.dex */
public final class DialogInterfaceOnDismissListenerC0069k implements DialogInterface.OnDismissListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ DialogInterfaceOnCancelListenerC0071m f1361a;

    public DialogInterfaceOnDismissListenerC0069k(DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m) {
        this.f1361a = dialogInterfaceOnCancelListenerC0071m;
    }

    @Override // android.content.DialogInterface.OnDismissListener
    public final void onDismiss(DialogInterface dialogInterface) {
        DialogInterfaceOnCancelListenerC0071m dialogInterfaceOnCancelListenerC0071m = this.f1361a;
        Dialog dialog = dialogInterfaceOnCancelListenerC0071m.f1372c0;
        if (dialog != null) {
            dialogInterfaceOnCancelListenerC0071m.onDismiss(dialog);
        }
    }
}
