package k1;

import java.io.IOException;

/* JADX INFO: loaded from: classes.dex */
public final class a extends IllegalStateException {
    public final /* synthetic */ int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public Exception f2861h;

    /* JADX WARN: 'super' call moved to the top of the method (can break code semantics) */
    public /* synthetic */ a(String str, int i2) {
        super(str);
        this.g = i2;
    }

    @Override // java.lang.Throwable
    public final Throwable getCause() {
        switch (this.g) {
            case 0:
                return this.f2861h;
            case 1:
                return this.f2861h;
            default:
                return (IOException) this.f2861h;
        }
    }
}
