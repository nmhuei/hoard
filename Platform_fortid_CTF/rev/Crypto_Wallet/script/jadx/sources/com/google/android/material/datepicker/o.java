package com.google.android.material.datepicker;

import android.icu.text.DateFormat;
import android.icu.text.DisplayContext;
import android.icu.util.TimeZone;
import android.os.Parcel;
import android.os.Parcelable;
import java.util.Arrays;
import java.util.Calendar;
import java.util.Date;
import java.util.GregorianCalendar;
import java.util.Locale;
import java.util.concurrent.atomic.AtomicReference;

/* JADX INFO: loaded from: classes.dex */
public final class o implements Comparable, Parcelable {
    public static final Parcelable.Creator<o> CREATOR = new N.h(12);
    public final Calendar g;

    /* JADX INFO: renamed from: h, reason: collision with root package name */
    public final int f1810h;

    /* JADX INFO: renamed from: i, reason: collision with root package name */
    public final int f1811i;

    /* JADX INFO: renamed from: j, reason: collision with root package name */
    public final int f1812j;

    /* JADX INFO: renamed from: k, reason: collision with root package name */
    public final int f1813k;

    /* JADX INFO: renamed from: l, reason: collision with root package name */
    public final long f1814l;

    /* JADX INFO: renamed from: m, reason: collision with root package name */
    public String f1815m;

    public o(Calendar calendar) {
        calendar.set(5, 1);
        Calendar calendarA = w.a(calendar);
        this.g = calendarA;
        this.f1810h = calendarA.get(2);
        this.f1811i = calendarA.get(1);
        this.f1812j = calendarA.getMaximum(7);
        this.f1813k = calendarA.getActualMaximum(5);
        this.f1814l = calendarA.getTimeInMillis();
    }

    public static o a(int i2, int i3) {
        Calendar calendarC = w.c(null);
        calendarC.set(1, i2);
        calendarC.set(2, i3);
        return new o(calendarC);
    }

    public static o b(long j2) {
        Calendar calendarC = w.c(null);
        calendarC.setTimeInMillis(j2);
        return new o(calendarC);
    }

    public final String c() {
        if (this.f1815m == null) {
            long timeInMillis = this.g.getTimeInMillis();
            Locale locale = Locale.getDefault();
            AtomicReference atomicReference = w.f1827a;
            DateFormat instanceForSkeleton = DateFormat.getInstanceForSkeleton("yMMMM", locale);
            instanceForSkeleton.setTimeZone(TimeZone.getTimeZone("UTC"));
            instanceForSkeleton.setContext(DisplayContext.CAPITALIZATION_FOR_STANDALONE);
            this.f1815m = instanceForSkeleton.format(new Date(timeInMillis));
        }
        return this.f1815m;
    }

    @Override // java.lang.Comparable
    public final int compareTo(Object obj) {
        return this.g.compareTo(((o) obj).g);
    }

    public final int d(o oVar) {
        if (!(this.g instanceof GregorianCalendar)) {
            throw new IllegalArgumentException("Only Gregorian calendars are supported.");
        }
        return (oVar.f1810h - this.f1810h) + ((oVar.f1811i - this.f1811i) * 12);
    }

    @Override // android.os.Parcelable
    public final int describeContents() {
        return 0;
    }

    public final boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof o)) {
            return false;
        }
        o oVar = (o) obj;
        return this.f1810h == oVar.f1810h && this.f1811i == oVar.f1811i;
    }

    public final int hashCode() {
        return Arrays.hashCode(new Object[]{Integer.valueOf(this.f1810h), Integer.valueOf(this.f1811i)});
    }

    @Override // android.os.Parcelable
    public final void writeToParcel(Parcel parcel, int i2) {
        parcel.writeInt(this.f1811i);
        parcel.writeInt(this.f1810h);
    }
}
