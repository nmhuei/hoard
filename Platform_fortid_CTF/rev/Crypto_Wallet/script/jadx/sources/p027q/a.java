package p027q;

import java.util.concurrent.CancellationException;

/* JADX INFO: loaded from: classes.dex */
public final class a {
    public static final a b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public static final a f2929c;

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final CancellationException f2930a;

    static {
        if (g.f2938d) {
            f2929c = null;
            b = null;
        } else {
            f2929c = new a(false, null);
            b = new a(true, null);
        }
    }

    public a(boolean z2, CancellationException cancellationException) {
        this.f2930a = cancellationException;
    }
}
