package androidx.fragment.app;

import android.os.Parcel;
import android.os.Parcelable;
import java.util.ArrayList;

/* JADX INFO: loaded from: classes.dex */
public final class H implements Parcelable {
    public static final Parcelable.Creator<H> CREATOR = new N.h(8);
    public ArrayList g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public ArrayList f1272h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public C0060b[] f1273i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public int f1274j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public String f1275k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public ArrayList f1276l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public ArrayList f1277m;

    /* JADX INFO: renamed from: n, reason: collision with root package name */
    public ArrayList f1278n;

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeStringList(this.g);
        parcel.writeStringList(this.f1272h);
        parcel.writeTypedArray(this.f1273i, i2);
        parcel.writeInt(this.f1274j);
        parcel.writeString(this.f1275k);
        parcel.writeStringList(this.f1276l);
        parcel.writeTypedList(this.f1277m);
        parcel.writeTypedList(this.f1278n);
    }
}
