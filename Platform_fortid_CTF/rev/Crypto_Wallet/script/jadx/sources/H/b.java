package H;

import Z.L;
import android.util.Log;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.List;

/* JADX INFO: loaded from: classes.dex */
public final class b implements Runnable {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final /* synthetic */ int f188a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final Object f189c;

    public /* synthetic */ b(Object obj, int i2, int i3) {
        this.f188a = i3;
        this.f189c = obj;
        this.b = i2;
    }

    @Override // java.lang.Runnable
    public final void run() {
        switch (this.f188a) {
            case 0:
                B.b bVar = (B.b) ((C.g) this.f189c).b;
                if (bVar != null) {
                    bVar.g(this.b);
                }
                break;
            case 1:
                ArrayList arrayList = (ArrayList) this.f189c;
                int size = arrayList.size();
                int i2 = 0;
                if (this.b == 1) {
                    while (i2 < size) {
                        ((androidx.emoji2.text.g) arrayList.get(i2)).a();
                        i2++;
                    }
                } else {
                    while (i2 < size) {
                        ((androidx.emoji2.text.g) arrayList.get(i2)).getClass();
                        i2++;
                    }
                }
                break;
            default:
                RecyclerView recyclerView = ((com.google.android.material.datepicker.k) this.f189c).f1780a0;
                if (!recyclerView.f1574u) {
                    L l2 = recyclerView.f1558l;
                    if (l2 != null) {
                        l2.x0(recyclerView, this.b);
                    } else {
                        Log.e("RecyclerView", "Cannot smooth scroll without a LayoutManager set. Call setLayoutManager with a non-null argument.");
                    }
                    break;
                }
                break;
        }
    }

    public b(List list, int i2, Throwable th) {
        this.f188a = 1;
        A.a.k(list, "initCallbacks cannot be null");
        this.f189c = new ArrayList(list);
        this.b = i2;
    }
}
