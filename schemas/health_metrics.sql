-- table: MIWDBSportSummaryTable
CREATE TABLE MIWDBSportSummaryTable(category TEXT NOT NULL, dimen TEXT NOT NULL, timeIn0TZ INTEGER NOT NULL, summary BLOB NOT NULL, PRIMARY KEY(category, dimen, timeIn0TZ) ON CONFLICT REPLACE);

-- table: MIWDBSportTable
CREATE TABLE MIWDBSportTable(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, category TEXT DEFAULT '', zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, sportFitnesId INTEGER, extra TEXT, cheat_info TEXT, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: blood_pressure
CREATE TABLE blood_pressure(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: blood_sugar
CREATE TABLE blood_sugar(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: body_momentum
CREATE TABLE body_momentum(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: calories
CREATE TABLE calories(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: calories_day
CREATE TABLE calories_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: dynamic
CREATE TABLE dynamic(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: ecg
CREATE TABLE ecg(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: energy
CREATE TABLE energy(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: energy_day
CREATE TABLE energy_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: fitness_summary_helper
CREATE TABLE fitness_summary_helper(key TEXT NOT NULL, date_time INTEGER NOT NULL, PRIMARY KEY(key, date_time) ON CONFLICT IGNORE);

-- table: goal_day
CREATE TABLE goal_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: grade_prediction
CREATE TABLE grade_prediction(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: headset
CREATE TABLE headset(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: health
CREATE TABLE health(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: heart_rate
CREATE TABLE heart_rate(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: heart_rate_day
CREATE TABLE heart_rate_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: intensity
CREATE TABLE intensity(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: intensity_day
CREATE TABLE intensity_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: lactate_threshold
CREATE TABLE lactate_threshold(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: light_sensitivity_value
CREATE TABLE light_sensitivity_value(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: local_privacy_authed
CREATE TABLE local_privacy_authed(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: mc_blood_pressure
CREATE TABLE mc_blood_pressure(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: mc_ecg
CREATE TABLE mc_ecg(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, value TEXT NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER NOT NULL DEFAULT 0, isUploaded INTEGER NOT NULL DEFAULT 0, extra TEXT, binaryIsUpload INTEGER DEFAULT 0, rawData BLOB DEFAULT '', PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: menstrual_symptoms
CREATE TABLE menstrual_symptoms(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: menstruation
CREATE TABLE menstruation(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: noise
CREATE TABLE noise(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: one_click_physical_examination
CREATE TABLE one_click_physical_examination(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: pai
CREATE TABLE pai(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: performance_status
CREATE TABLE performance_status(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: physical_fitness_status
CREATE TABLE physical_fitness_status(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: red_dot_day
CREATE TABLE red_dot_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: running_ability_index
CREATE TABLE running_ability_index(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep
CREATE TABLE sleep(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep_day
CREATE TABLE sleep_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep_diary
CREATE TABLE sleep_diary(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, project_id INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time, project_id) ON CONFLICT REPLACE);

-- table: sleep_hr_Spo2_binary
CREATE TABLE sleep_hr_Spo2_binary(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, value TEXT NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER NOT NULL DEFAULT 0, isUploaded INTEGER NOT NULL DEFAULT 0, extra TEXT, binaryIsUpload INTEGER DEFAULT 0, rawData BLOB DEFAULT '', PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep_incomplete
CREATE TABLE sleep_incomplete(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, value TEXT NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER NOT NULL DEFAULT 0, isUploaded INTEGER NOT NULL DEFAULT 0, extra TEXT, binaryIsUpload INTEGER DEFAULT 0, rawData BLOB DEFAULT '', PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep_original_data
CREATE TABLE sleep_original_data(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, value TEXT NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER NOT NULL DEFAULT 0, isUploaded INTEGER NOT NULL DEFAULT 0, extra TEXT, binaryIsUpload INTEGER DEFAULT 0, rawData BLOB DEFAULT '', PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sleep_wake_circle
CREATE TABLE sleep_wake_circle(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, project_id INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time, project_id) ON CONFLICT REPLACE);

-- table: snail_snore
CREATE TABLE snail_snore(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: spo2
CREATE TABLE spo2(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: spo2_day
CREATE TABLE spo2_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: sport_justdance_song
CREATE TABLE sport_justdance_song(time INTEGER NOT NULL, value TEXT NOT NULL, isUploaded INTEGER DEFAULT 0, extra TEXT NOT NULL, PRIMARY KEY(time) ON CONFLICT REPLACE);

-- table: steps
CREATE TABLE steps(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: steps_day
CREATE TABLE steps_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: stress
CREATE TABLE stress(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: stress_day
CREATE TABLE stress_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: temperature
CREATE TABLE temperature(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: temperature_characteristic
CREATE TABLE temperature_characteristic(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: temperature_local_day
CREATE TABLE temperature_local_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: temperature_trend
CREATE TABLE temperature_trend(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: third_synapsor_blood_glucose
CREATE TABLE third_synapsor_blood_glucose(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: training_load
CREATE TABLE training_load(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: valid_stand
CREATE TABLE valid_stand(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: valid_stand_day
CREATE TABLE valid_stand_day(sid TEXT NOT NULL, key TEXT NOT NULL, tag TEXT, time INTEGER NOT NULL, zone_offset INTEGER NOT NULL, zone_name TEXT, valueList BLOB, value TEXT NOT NULL, time_zero INTEGER NOT NULL, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: vitality
CREATE TABLE vitality(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: vo2_max
CREATE TABLE vo2_max(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: watch_daytime_sleep
CREATE TABLE watch_daytime_sleep(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: watch_night_sleep
CREATE TABLE watch_night_sleep(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);

-- table: weight
CREATE TABLE weight(sid TEXT NOT NULL, key TEXT NOT NULL, time INTEGER NOT NULL, value TEXT NOT NULL, zone_offset INTEGER NOT NULL, time_zero INTEGER NOT NULL, zone_name TEXT, deleted INTEGER DEFAULT 0, isUploaded INTEGER DEFAULT 0, PRIMARY KEY(sid, key, time) ON CONFLICT REPLACE);
