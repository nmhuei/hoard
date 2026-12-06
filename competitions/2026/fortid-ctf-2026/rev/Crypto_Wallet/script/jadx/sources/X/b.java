package X;

import android.content.res.AssetManager;
import android.os.Build;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.Serializable;
import java.util.concurrent.Executor;

/* JADX INFO: loaded from: classes.dex */
public final class b {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final Executor f614a;
    public final f b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final byte[] f615c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final File f616d;

    /* JADX INFO: renamed from: e, reason: collision with root package name */
    public final String f617e;
    public boolean f = false;
    public c[] g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public byte[] f618h;

    public b(AssetManager assetManager, Executor executor, f fVar, String str, File file) {
        this.f614a = executor;
        this.b = fVar;
        this.f617e = str;
        this.f616d = file;
        int i2 = Build.VERSION.SDK_INT;
        byte[] bArr = null;
        if (i2 <= 34) {
            switch (i2) {
                case 26:
                    bArr = g.g;
                    break;
                case 27:
                    bArr = g.f;
                    break;
                case 28:
                case 29:
                case 30:
                    bArr = g.f628e;
                    break;
                case 31:
                case 32:
                case 33:
                case 34:
                    bArr = g.f627d;
                    break;
            }
        }
        this.f615c = bArr;
    }

    public final FileInputStream a(AssetManager assetManager, String str) {
        try {
            return assetManager.openFd(str).createInputStream();
        } catch (FileNotFoundException e2) {
            String message = e2.getMessage();
            if (message != null && message.contains("compressed")) {
                this.b.u();
            }
            return null;
        }
    }

    public final void b(final int i2, final Serializable serializable) {
        this.f614a.execute(new Runnable() { // from class: X.a
            @Override // java.lang.Runnable
            public final void run() {
                this.f612a.b.n(i2, serializable);
            }
        });
    }
}
