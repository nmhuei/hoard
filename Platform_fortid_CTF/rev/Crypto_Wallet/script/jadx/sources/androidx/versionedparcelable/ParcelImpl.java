package androidx.versionedparcelable;

import N.h;
import android.annotation.SuppressLint;
import android.os.Parcel;
import android.os.Parcelable;
import p008f0.b;
import p008f0.c;

/* JADX INFO: loaded from: classes.dex */
@SuppressLint({"BanParcelableUsage"})
public class ParcelImpl implements Parcelable {
    public static final Parcelable.Creator<ParcelImpl> CREATOR = new h(13);
    public final c g;

    public ParcelImpl(Parcel parcel) {
        this.g = new b(parcel).g();
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        new b(parcel).i(this.g);
    }
}
