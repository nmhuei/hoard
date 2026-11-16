package p011i;

import android.content.DialogInterface;
import android.view.KeyEvent;
import android.view.View;
import android.view.Window;
import p006e.DialogInterfaceC0102f;

/* JADX INFO: loaded from: classes.dex */
public final class n implements DialogInterface.OnKeyListener, DialogInterface.OnClickListener, DialogInterface.OnDismissListener, x {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public E f2530a;
    public DialogInterfaceC0102f b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public i f2531c;

    @Override // p011i.x
    public final void a(m mVar, boolean z2) {
        DialogInterfaceC0102f dialogInterfaceC0102f;
        if ((z2 || mVar == this.f2530a) && (dialogInterfaceC0102f = this.b) != null) {
            dialogInterfaceC0102f.dismiss();
        }
    }

    @Override // p011i.x
    public final boolean l(m mVar) {
        return false;
    }

    @Override // android.content.DialogInterface.OnClickListener
    public final void onClick(DialogInterface dialogInterface, int i2) {
        i iVar = this.f2531c;
        if (iVar.f == null) {
            iVar.f = new h(iVar);
        }
        this.f2530a.q(iVar.f.getItem(i2), null, 0);
    }

    @Override // android.content.DialogInterface.OnDismissListener
    public final void onDismiss(DialogInterface dialogInterface) {
        this.f2531c.a(this.f2530a, true);
    }

    @Override // android.content.DialogInterface.OnKeyListener
    public final boolean onKey(DialogInterface dialogInterface, int i2, KeyEvent keyEvent) {
        Window window;
        View decorView;
        KeyEvent.DispatcherState keyDispatcherState;
        View decorView2;
        KeyEvent.DispatcherState keyDispatcherState2;
        E e2 = this.f2530a;
        if (i2 == 82 || i2 == 4) {
            if (keyEvent.getAction() == 0 && keyEvent.getRepeatCount() == 0) {
                Window window2 = this.b.getWindow();
                if (window2 != null && (decorView2 = window2.getDecorView()) != null && (keyDispatcherState2 = decorView2.getKeyDispatcherState()) != null) {
                    keyDispatcherState2.startTracking(keyEvent, this);
                    return true;
                }
            } else if (keyEvent.getAction() == 1 && !keyEvent.isCanceled() && (window = this.b.getWindow()) != null && (decorView = window.getDecorView()) != null && (keyDispatcherState = decorView.getKeyDispatcherState()) != null && keyDispatcherState.isTracking(keyEvent)) {
                e2.c(true);
                dialogInterface.dismiss();
                return true;
            }
        }
        return e2.performShortcut(i2, keyEvent, 0);
    }
}
