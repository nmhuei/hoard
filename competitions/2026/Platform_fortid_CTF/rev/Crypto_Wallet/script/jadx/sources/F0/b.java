package F0;

import android.graphics.RectF;
import java.util.Arrays;

/* JADX INFO: loaded from: classes.dex */
public final class b implements c {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final c f89a;
    public final float b;

    public b(float f, c cVar) {
        while (cVar instanceof b) {
            cVar = ((b) cVar).f89a;
            f += ((b) cVar).b;
        }
        this.f89a = cVar;
        this.b = f;
    }

    @Override // F0.c
    public final float a(RectF rectF) {
        return Math.max(0.0f, this.f89a.a(rectF) + this.b);
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof b)) {
            return false;
        }
        b bVar = (b) obj;
        return this.f89a.equals(bVar.f89a) && this.b == bVar.b;
    }

    public final int hashCode() {
        return Arrays.hashCode(new Object[]{this.f89a, Float.valueOf(this.b)});
    }
}
