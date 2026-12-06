package androidx.fragment.app;

import android.os.Bundle;
import android.os.Parcel;
import android.os.Parcelable;

/* JADX INFO: loaded from: classes.dex */
public final class K implements Parcelable {
    public static final Parcelable.Creator<K> CREATOR = new N.h(9);
    public final String g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final String f1283h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final boolean f1284i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f1285j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f1286k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final String f1287l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public final boolean f1288m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public final boolean f1289n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public final boolean f1290o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public final Bundle f1291p;

    /* JADX INFO: renamed from: q, reason: collision with root package name */
    public final boolean f1292q;

    /* JADX INFO: renamed from: r, reason: collision with root package name */
    public final int f1293r;

    /* JADX INFO: renamed from: s, reason: collision with root package name */
    public Bundle f1294s;

    public K(AbstractComponentCallbacksC0075q abstractComponentCallbacksC0075q) {
        this.g = abstractComponentCallbacksC0075q.getClass().getName();
        this.f1283h = abstractComponentCallbacksC0075q.f1406e;
        this.f1284i = abstractComponentCallbacksC0075q.f1412m;
        this.f1285j = abstractComponentCallbacksC0075q.f1421v;
        this.f1286k = abstractComponentCallbacksC0075q.f1422w;
        this.f1287l = abstractComponentCallbacksC0075q.f1423x;
        this.f1288m = abstractComponentCallbacksC0075q.f1386A;
        this.f1289n = abstractComponentCallbacksC0075q.f1411l;
        this.f1290o = abstractComponentCallbacksC0075q.f1425z;
        this.f1291p = abstractComponentCallbacksC0075q.f;
        this.f1292q = abstractComponentCallbacksC0075q.f1424y;
        this.f1293r = abstractComponentCallbacksC0075q.f1396L.ordinal();
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    public final String toString() {
        StringBuilder sb = new StringBuilder(128);
        sb.append("FragmentState{");
        sb.append(this.g);
        sb.append(" (");
        sb.append(this.f1283h);
        sb.append(")}:");
        if (this.f1284i) {
            sb.append(" fromLayout");
        }
        int i2 = this.f1286k;
        if (i2 != 0) {
            sb.append(" id=0x");
            sb.append(Integer.toHexString(i2));
        }
        String str = this.f1287l;
        if (str != null && !str.isEmpty()) {
            sb.append(" tag=");
            sb.append(str);
        }
        if (this.f1288m) {
            sb.append(" retainInstance");
        }
        if (this.f1289n) {
            sb.append(" removing");
        }
        if (this.f1290o) {
            sb.append(" detached");
        }
        if (this.f1292q) {
            sb.append(" hidden");
        }
        return sb.toString();
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeString(this.g);
        parcel.writeString(this.f1283h);
        parcel.writeInt(this.f1284i ? 1 : 0);
        parcel.writeInt(this.f1285j);
        parcel.writeInt(this.f1286k);
        parcel.writeString(this.f1287l);
        parcel.writeInt(this.f1288m ? 1 : 0);
        parcel.writeInt(this.f1289n ? 1 : 0);
        parcel.writeInt(this.f1290o ? 1 : 0);
        parcel.writeBundle(this.f1291p);
        parcel.writeInt(this.f1292q ? 1 : 0);
        parcel.writeBundle(this.f1294s);
        parcel.writeInt(this.f1293r);
    }

    public K(Parcel parcel) {
        this.g = parcel.readString();
        this.f1283h = parcel.readString();
        this.f1284i = parcel.readInt() != 0;
        this.f1285j = parcel.readInt();
        this.f1286k = parcel.readInt();
        this.f1287l = parcel.readString();
        this.f1288m = parcel.readInt() != 0;
        this.f1289n = parcel.readInt() != 0;
        this.f1290o = parcel.readInt() != 0;
        this.f1291p = parcel.readBundle();
        this.f1292q = parcel.readInt() != 0;
        this.f1294s = parcel.readBundle();
        this.f1293r = parcel.readInt();
    }
}
