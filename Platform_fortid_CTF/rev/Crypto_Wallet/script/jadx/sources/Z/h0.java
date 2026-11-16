package Z;

import android.os.Parcel;
import android.os.Parcelable;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class h0 implements Parcelable {
    public static final Parcelable.Creator<h0> CREATOR = new N.h(3);
    public int g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public int f757h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public int f758i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int[] f759j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public int f760k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public int[] f761l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public ArrayList f762m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public boolean f763n;

    /* JADX INFO: renamed from: o, reason: collision with root package name */
    public boolean f764o;

    /* JADX INFO: renamed from: p, reason: collision with root package name */
    public boolean f765p;

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeInt(this.g);
        parcel.writeInt(this.f757h);
        parcel.writeInt(this.f758i);
        if (this.f758i > 0) {
            parcel.writeIntArray(this.f759j);
        }
        parcel.writeInt(this.f760k);
        if (this.f760k > 0) {
            parcel.writeIntArray(this.f761l);
        }
        parcel.writeInt(this.f763n ? 1 : 0);
        parcel.writeInt(this.f764o ? 1 : 0);
        parcel.writeInt(this.f765p ? 1 : 0);
        parcel.writeList(this.f762m);
    }
}
