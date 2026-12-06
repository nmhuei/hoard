package F0;

import android.graphics.Canvas;
import android.graphics.Matrix;
import java.util.ArrayList;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class n extends t {

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final /* synthetic */ ArrayList f153c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final /* synthetic */ Matrix f154d;

    public n(ArrayList arrayList, Matrix matrix) {
        this.f153c = arrayList;
        this.f154d = matrix;
    }

    @Override // F0.t
    public final void a(Matrix matrix, E0.a aVar, int i2, Canvas canvas) {
        Iterator it = this.f153c.iterator();
        while (it.hasNext()) {
            ((t) it.next()).a(this.f154d, aVar, i2, canvas);
        }
    }
}
