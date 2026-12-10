import datetime
import hdate
from hdate import Location, Months, HebrewDate

JEWISH_EPOCH = -1373429  # Rata Die: day 1 = 0001-01-01 Gregorian
CHALAKIM_PER_MINUTE = 18
CHALAKIM_PER_HOUR = 1080
CHALAKIM_PER_DAY = 25920  # 24 * 1080
CHALAKIM_PER_MONTH = 765433  # (29 * 24 + 12) * 1080 + 793
CHALAKIM_MOLAD_TOHU = 31524  # 1d 5h 204p from Sunday 6pm before BaHaRaD
# Har Habayis longitude 35.2354° E = 2h 20m 56.496s ahead of UTC
JERUSALEM_LMT_OFFSET = datetime.timedelta(
    hours=2, minutes=20, seconds=56, milliseconds=496
)
KIDDUSH_LEVANA_EARLIEST_OFFSET = datetime.timedelta(hours=72)
# Half of a synodic month (29d 12h 793p / 2 = 14d 18h 22m 1.666667s)
KIDDUSH_LEVANA_LATEST_OFFSET = datetime.timedelta(
    days=14, hours=18, minutes=22, seconds=1, microseconds=666667
)


class Molad:
    def __init__(self, day, hours, minutes, am_or_pm, chalakim, friendly, timestamp=None):
        self.day = day
        self.hours = hours
        self.minutes = minutes
        self.am_or_pm = am_or_pm
        self.chalakim = chalakim
        self.friendly = friendly
        self.timestamp = timestamp


class RoshChodesh:
    def __init__(self, month, text, days, gdays=None):
        self.month = month
        self.text = text
        self.days = days
        self.gdays = gdays


class KiddushLevana:
    def __init__(self, earliest, latest, can_say, month=None):
        self.earliest = earliest
        self.latest = latest
        self.can_say = can_say
        self.month = month


class MoladDetails:
    def __init__(
        self,
        molad: Molad,
        is_shabbos_mevorchim: bool,
        is_upcoming_shabbos_mevorchim: bool,
        rosh_chodesh: RoshChodesh,
        kiddush_levana: KiddushLevana = None,
    ):
        self.molad = molad
        self.is_shabbos_mevorchim = is_shabbos_mevorchim
        self.is_upcoming_shabbos_mevorchim = is_upcoming_shabbos_mevorchim
        self.rosh_chodesh = rosh_chodesh
        self.kiddush_levana = kiddush_levana


class MoladHelper:
    # Month numbering: TISHREI=1, MARCHESHVAN=2, KISLEV=3, TEVET=4, SHVAT=5,
    #                  ADAR=6, ADAR_I=7, ADAR_II=8, NISAN=9, IYYAR=10, SIVAN=11, 
    #                  TAMMUZ=12, AV=13, ELUL=14

    config = None

    def __init__(self, config):
        self.config = config
    
    def _get_molad_month_index(self, hdate_month, is_leap):
        """Convert hdate month to molad calculation index (0-based from Tishrei).
        
        Molad calculations count months from Tishrei:
        Non-leap: Tishrei=0, Cheshvan=1, Kislev=2, Tevet=3, Shevat=4, Adar=5,
                  Nisan=6, Iyar=7, Sivan=8, Tammuz=9, Av=10, Elul=11
        Leap:     Tishrei=0, Cheshvan=1, Kislev=2, Tevet=3, Shevat=4, Adar I=5, Adar II=6,
                  Nisan=7, Iyar=8, Sivan=9, Tammuz=10, Av=11, Elul=12
        """
        if hdate_month <= 5:  # TISHREI(1) through SHVAT(5)
            return hdate_month - 1
        elif hdate_month == 6:  # ADAR (non-leap year)
            return 5
        elif hdate_month == 7:  # ADAR_I (leap year)
            return 5
        elif hdate_month == 8:  # ADAR_II (leap year)
            return 6
        else:  # NISAN(9) through ELUL(14)
            # In non-leap: NISAN=6, IYYAR=7, SIVAN=8, TAMMUZ=9, AV=10, ELUL=11
            # In leap: NISAN=7, IYYAR=8, SIVAN=9, TAMMUZ=10, AV=11, ELUL=12
            offset = 7 if is_leap else 6
            return hdate_month - 9 + offset

    def _get_timezone(self):
        if self.config and self.config.time_zone:
            return self.get_current_location().timezone
        return datetime.timezone.utc

    def get_molad_for_month(self, year: int, month: int) -> Molad:
        """Calculate the molad for a specific Hebrew year and hdate month."""
        is_leap = HebrewDate(year, 1, 1).is_leap_year()
        molad_month = self._get_molad_month_index(month, is_leap)

        months_elapsed = (
            235 * ((year - 1) // 19)
            + 12 * ((year - 1) % 19)
            + (7 * ((year - 1) % 19) + 1) // 19
            + molad_month
        )
        total_chalakim = CHALAKIM_MOLAD_TOHU + CHALAKIM_PER_MONTH * months_elapsed
        conjunction_day = total_chalakim // CHALAKIM_PER_DAY
        remaining = total_chalakim % CHALAKIM_PER_DAY
        abs_date = conjunction_day + JEWISH_EPOCH

        molad_hour = remaining // CHALAKIM_PER_HOUR
        remaining %= CHALAKIM_PER_HOUR
        minutes = remaining // CHALAKIM_PER_MINUTE
        chalakim = remaining % CHALAKIM_PER_MINUTE

        # Jewish day starts at 6 pm
        if molad_hour >= 6:
            abs_date += 1
        hour_24 = (molad_hour + 18) % 24

        gdate = datetime.date.fromordinal(abs_date)
        daynm = self.get_day_of_week(gdate)
        pm = "pm" if hour_24 >= 12 else "am"
        hours = hour_24 % 12 or 12
        friendly = f"{daynm}, {hours}:{minutes:02d} {pm} and {chalakim} chalakim"

        dt_lmt = (
            datetime.datetime(
                gdate.year,
                gdate.month,
                gdate.day,
                hour_24,
                minutes,
                tzinfo=datetime.timezone.utc,
            )
            + datetime.timedelta(microseconds=round(chalakim * 10_000_000 / 3))
        )
        dt_utc = dt_lmt - JERUSALEM_LMT_OFFSET
        timestamp = dt_utc.astimezone(self._get_timezone())

        return Molad(
            day=daynm,
            hours=hours,
            minutes=minutes,
            am_or_pm=pm,
            chalakim=chalakim,
            friendly=friendly,
            timestamp=timestamp,
        )

    def get_actual_molad(self, date) -> Molad:
        """Calculate the molad for the next month."""
        next_month_data = self.get_next_month(date)
        return self.get_molad_for_month(
            next_month_data["year"], next_month_data["month"]
        )

    def get_hebrew_date(self, date):
        """Convert Gregorian date to Hebrew date information."""
        h = HebrewDate.from_gdate(date)
        return {
            "year": h.year,
            "month": h.month.value,
            "day": h.day,
        }

    def get_next_month(self, date):
        """Get the next Hebrew month."""
        h = HebrewDate.from_gdate(date)
        year = h.year
        month = h.month.value
        
        if month == 14:  # ELUL -> TISHREI of next year
            month = 1
            year = year + 1
        elif month == 6:  # ADAR (non-leap year) -> NISAN
            month = 9
        elif month == 5:  # SHVAT
            # Check if THIS year is a leap year to determine next month
            is_leap = HebrewDate(year, 1, 1).is_leap_year()
            # In leap year: SHVAT -> ADAR_I
            # In non-leap: SHVAT -> ADAR
            month = 7 if is_leap else 6
        else:
            month = month + 1

        return {"year": year, "month": month}

    def get_gdate(self, hebrew_date_dict, day):
        """Convert Hebrew date to Gregorian date."""
        month = hebrew_date_dict["month"]
        year = hebrew_date_dict["year"]
        
        # Validate day is within month's range
        temp_date = HebrewDate(year, month, 1)
        max_days = temp_date.days_in_month(Months(month))
        actual_day = min(day, max_days)
        
        hebrew_date = HebrewDate(year, month, actual_day)
        return hebrew_date.to_gdate()

    def get_day_of_week(self, gdate):
        weekday = gdate.strftime("%A")

        if weekday == "Saturday":
            weekday = "Shabbos"

        return weekday

    def get_rosh_chodesh_days(self, date) -> RoshChodesh:
        """Calculate Rosh Chodesh days for the upcoming month."""
        this_month = self.get_hebrew_date(date)
        next_month = self.get_next_month(date)

        # Format month name for display
        next_month_name = self._format_month_name(next_month["month"])

        # no Rosh Chodesh Tishrei
        if next_month["month"] == 1:
            return RoshChodesh(
                month = next_month_name,
                text = "",
                days = [],
                gdays = [],
            )

        # Check if current month has 30 days (determines if Rosh Chodesh is 1 or 2 days)
        temp_date = HebrewDate(this_month["year"], this_month["month"], 1)
        days_in_current_month = temp_date.days_in_month(Months(this_month["month"]))
        
        gdate_second = self.get_gdate(next_month, 1)
        second = self.get_day_of_week(gdate_second)

        if days_in_current_month == 30:
            # Two-day Rosh Chodesh
            gdate_first = self.get_gdate(this_month, 30)
            first = self.get_day_of_week(gdate_first)
            return RoshChodesh(
                month=next_month_name,
                text=first + " & " + second,
                days=[first, second],
                gdays=[gdate_first, gdate_second],
            )
        else:
            # One-day Rosh Chodesh
            return RoshChodesh(
                month=next_month_name,
                text=second,
                days=[second],
                gdays=[gdate_second],
            )
    
    def _format_month_name(self, month_value):
        """Format month name from Months enum value for display."""
        month_enum = Months(month_value)
        month_name = month_enum.name.replace('_', ' ').title()
        
        # Apply special formatting rules
        month_name = month_name.replace(' Ii', ' II')
        
        # Handle specific month name conversions
        name_mapping = {
            'Marcheshvan': 'Cheshvan',
            'Shvat': 'Shevat',
            'Iyyar': 'Iyar',
            'Nisan': 'Nissan',
        }
        
        return name_mapping.get(month_name, month_name)

    def get_shabbos_mevorchim_english_date(self, date):
        this_month = self.get_hebrew_date(date)
        gdate = self.get_gdate(this_month, 30)

        idx = (gdate.weekday() + 1) % 7
        sat_date = gdate - datetime.timedelta(7+idx-6)

        return sat_date
    
    def get_shabbos_mevorchim_hebrew_day_of_month(self, date):
        gdate = self.get_shabbos_mevorchim_english_date(date)
        h = HebrewDate.from_gdate(gdate)
        return h.day
    
    def is_shabbos_mevorchim(self, date) -> bool:
        """Check if the given date/time is Shabbos Mevorchim."""
        loc = self.get_current_location()
        
        # Get Hebrew date and adjust for sunset
        h = HebrewDate.from_gdate(date)
        hd = h.day
        z = hdate.Zmanim(date=date.date(), location=loc)

        # Make date timezone-aware for comparison
        tz = loc.timezone
        date_aware = date.replace(tzinfo=tz) if date.tzinfo is None else date
        
        if date_aware > z.shkia.local:
            hd += 1
            date = date + datetime.timedelta(days=1)


        is_shabbat = hdate.HDateInfo(date=date, diaspora=loc.diaspora).is_shabbat
        sm = self.get_shabbos_mevorchim_hebrew_day_of_month(date)
        
        return is_shabbat and hd == sm and h.month != Months.ELUL
    
    def is_upcoming_shabbos_mevorchim(self, date) -> bool:
        weekday_sunday_as_zero = (date.weekday() + 1) % 7
        upcoming_saturday =  date - datetime.timedelta(days=weekday_sunday_as_zero) + datetime.timedelta(days=6)
        upcoming_saturday_at_midnight = datetime.datetime.combine(upcoming_saturday, datetime.datetime.min.time())

        return self.is_shabbos_mevorchim(upcoming_saturday_at_midnight)

    def get_current_location(self) -> Location:
        return Location(
            latitude=self.config.latitude,
            longitude=self.config.longitude,
            timezone=self.config.time_zone,
            diaspora=True,
        )

    def get_kiddush_levana(self, date) -> KiddushLevana:
        """Calculate the Kiddush Levana window (earliest, latest, and whether it can be said)."""
        tz = self._get_timezone()
        if not isinstance(date, datetime.datetime):
            date_aware = datetime.datetime.combine(date, datetime.time.min, tzinfo=tz)
        elif date.tzinfo is None:
            date_aware = date.replace(tzinfo=tz)
        else:
            date_aware = date

        local_date = date_aware.astimezone(tz).date()
        this_month = self.get_hebrew_date(local_date)
        molad_this = self.get_molad_for_month(this_month["year"], this_month["month"])
        molad_this_utc = molad_this.timestamp.astimezone(datetime.timezone.utc)
        latest_this_utc = molad_this_utc + KIDDUSH_LEVANA_LATEST_OFFSET

        if date_aware <= latest_this_utc:
            earliest = (molad_this_utc + KIDDUSH_LEVANA_EARLIEST_OFFSET).astimezone(tz)
            latest = latest_this_utc.astimezone(tz)
            month_name = self._format_month_name(this_month["month"])
        else:
            next_month = self.get_next_month(local_date)
            molad_next = self.get_molad_for_month(
                next_month["year"], next_month["month"]
            )
            molad_next_utc = molad_next.timestamp.astimezone(datetime.timezone.utc)
            earliest = (molad_next_utc + KIDDUSH_LEVANA_EARLIEST_OFFSET).astimezone(tz)
            latest = (molad_next_utc + KIDDUSH_LEVANA_LATEST_OFFSET).astimezone(tz)
            month_name = self._format_month_name(next_month["month"])

        can_say = earliest <= date_aware <= latest
        return KiddushLevana(
            earliest=earliest,
            latest=latest,
            can_say=can_say,
            month=month_name,
        )

    def can_say_kiddush_levana(self, date) -> bool:
        """Return True if Kiddush Levana can be said at the given date/time."""
        return self.get_kiddush_levana(date).can_say

    def get_molad(self, date) -> MoladDetails:
        molad = self.get_actual_molad(date)
        is_shabbos_mevorchim = self.is_shabbos_mevorchim(date)
        is_upcoming_shabbos_mevorchim = self.is_upcoming_shabbos_mevorchim(date)
        rosh_chodesh = self.get_rosh_chodesh_days(date)
        kiddush_levana = self.get_kiddush_levana(date)

        return MoladDetails(
            molad,
            is_shabbos_mevorchim,
            is_upcoming_shabbos_mevorchim,
            rosh_chodesh,
            kiddush_levana,
        )