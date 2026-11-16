package I0;

import android.view.View;
import android.widget.AdapterView;
import p013j.F0;
import p013j.N;
import p013j.Q;

/* JADX INFO: loaded from: classes.dex */
public final class x implements AdapterView.OnItemClickListener {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f384a;
    public final /* synthetic */ Object b;

    public /* synthetic */ x(int i2, Object obj) {
        this.f384a = i2;
        this.b = obj;
    }

    @Override // android.widget.AdapterView.OnItemClickListener
    public final void onItemClick(AdapterView adapterView, View view, int i2, long j2) {
        Object item;
        switch (this.f384a) {
            case 0:
                z zVar = (z) this.b;
                if (i2 < 0) {
                    F0 f2 = zVar.f387e;
                    item = !f2.f2621z.isShowing() ? null : f2.f2600c.getSelectedItem();
                } else {
                    item = zVar.getAdapter().getItem(i2);
                }
                z.a(zVar, item);
                AdapterView.OnItemClickListener onItemClickListener = zVar.getOnItemClickListener();
                F0 f3 = zVar.f387e;
                if (onItemClickListener != null) {
                    if (view == null || i2 < 0) {
                        view = f3.f2621z.isShowing() ? f3.f2600c.getSelectedView() : null;
                        i2 = !f3.f2621z.isShowing() ? -1 : f3.f2600c.getSelectedItemPosition();
                        j2 = !f3.f2621z.isShowing() ? Long.MIN_VALUE : f3.f2600c.getSelectedItemId();
                    }
                    onItemClickListener.onItemClick(f3.f2600c, view, i2, j2);
                }
                f3.dismiss();
                break;
            default:
                N n2 = (N) this.b;
                n2.f2648G.setSelection(i2);
                Q q2 = n2.f2648G;
                if (q2.getOnItemClickListener() != null) {
                    q2.performItemClick(view, i2, n2.f2646D.getItemId(i2));
                }
                n2.dismiss();
                break;
        }
    }
}
