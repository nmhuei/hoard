package Q0;

import java.io.BufferedReader;
import java.util.Iterator;

/* JADX INFO: loaded from: classes.dex */
public final class b implements X0.b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final BufferedReader f581a;

    public b(BufferedReader bufferedReader) {
        this.f581a = bufferedReader;
    }

    @Override // X0.b
    public final Iterator iterator() {
        return new a(this);
    }
}
