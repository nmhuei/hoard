package X;

import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.util.Objects;

/* JADX INFO: loaded from: classes.dex */
public final class m {

    /* JADX INFO: renamed from: a, reason: collision with root package name */
    public final int f634a;
    public final int b;

    /* JADX INFO: renamed from: c, reason: collision with root package name */
    public final long f635c;

    /* JADX INFO: renamed from: d, reason: collision with root package name */
    public final long f636d;

    public m(int i2, int i3, long j2, long j3) {
        this.f634a = i2;
        this.b = i3;
        this.f635c = j2;
        this.f636d = j3;
    }

    public static m a(File file) throws IOException {
        DataInputStream dataInputStream = new DataInputStream(new FileInputStream(file));
        try {
            m mVar = new m(dataInputStream.readInt(), dataInputStream.readInt(), dataInputStream.readLong(), dataInputStream.readLong());
            dataInputStream.close();
            return mVar;
        } catch (Throwable th) {
            try {
                dataInputStream.close();
            } catch (Throwable th2) {
                th.addSuppressed(th2);
            }
            throw th;
        }
    }

    public final void b(File file) throws IOException {
        file.delete();
        DataOutputStream dataOutputStream = new DataOutputStream(new FileOutputStream(file));
        try {
            dataOutputStream.writeInt(this.f634a);
            dataOutputStream.writeInt(this.b);
            dataOutputStream.writeLong(this.f635c);
            dataOutputStream.writeLong(this.f636d);
            dataOutputStream.close();
        } catch (Throwable th) {
            try {
                dataOutputStream.close();
            } catch (Throwable th2) {
                th.addSuppressed(th2);
            }
            throw th;
        }
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (obj == null || !(obj instanceof m)) {
            return false;
        }
        m mVar = (m) obj;
        return this.b == mVar.b && this.f635c == mVar.f635c && this.f634a == mVar.f634a && this.f636d == mVar.f636d;
    }

    public final int hashCode() {
        return Objects.hash(Integer.valueOf(this.b), Long.valueOf(this.f635c), Integer.valueOf(this.f634a), Long.valueOf(this.f636d));
    }
}
