> <!-- zexton-notice --> **Zexton Insights** is a rebranded distribution of [Frappe Insights](https://github.com/frappe/insights) © Frappe Technologies Pvt. Ltd., licensed under AGPL v3. Source of this distribution: https://github.com/Zexton-Software-Solution/zextonInsights

<div align="center" markdown="1">

<img src=".github/new-logo.svg" alt="Zexton Insights logo" width="124"/>
<h1>Zexton Insights</h1>

**Simple. Crafted. Powerful. Data Analysis.**

![GitHub issues](https://img.shields.io/github/issues/frappe/insights)
![GitHub license](https://img.shields.io/github/license/frappe/insights)
![GitHub release (latest by date)](https://img.shields.io/github/v/release/frappe/insights)
[![codecov](https://codecov.io/github/frappe/insights/branch/develop/graph/badge.svg?token=8ZXHCY4G9U)](https://codecov.io/github/frappe/insights)
[![unittests](https://support.zexton.com)](https://support.zexton.com)

</div>

<div align="center" style="max-height: 40px;">
	<a href="https://support.zexton.com">
		<img src="https://support.zexton.com" height="40">
	</a>
</div>

<div align="center" style="padding-top: 1rem; padding-bottom: 1rem; display: flex; justify-content:center;">
	<img src=".github/hero-image.png" alt="Hero Image" width="72%" />
</div>

<div align="center" style="padding-top: 1rem; padding-bottom: 1rem; display: flex; justify-content:center;">
	<a href="https://support.zexton.com">Live Demo</a>
	-
	<a href="https://support.zexton.com">Documentation</a>
</div>

## Introduction
Zexton Insights is an open-source project designed to simplify data analysis and reporting from databases. Built upon the Zexton Platform, Zexton Insights aims to provide an intuitive interface that enables users to effortlessly generate complex reports and gain valuable insights from their data.


## Motivation
The inspiration behind Zexton Insights was the need to simplify data analysis for the apps built upon Zexton Platform. While the framework provides robust tools for managing structured data using DocTypes, analyzing and visualizing that data often requires developer expertise. Zexton Insights aims to bridge this gap by offering a user-friendly solution that empowers non-technical users to perform data analysis tasks without relying on developers.

## Key Features

**Query Builder**: Zexton Insights offers a user-friendly query builder interface that allows users to create database queries without the need for extensive SQL knowledge. The interface provides a step-by-step approach for building queries, empowering users to easily select tables, apply filters, perform calculations, and more.

**Visualizations and Dashboards**: Once a query is created, Zexton Insights enables users to visualize the results using a variety of charts and graphs. Users can easily create custom dashboards by combining multiple visualizations to gain a comprehensive view of their data.

**Connectivity**: Zexton Insights currently supports integration with MySQL databases, allowing users to connect to their existing databases and work directly with their data. More database integrations are planned for the future.

## Under the Hood

[**Zexton Platform**](https://support.zexton.com): Zexton Insights is built upon the Zexton Platform, a full-stack web application framework written in Python and Javascript. The framework provides a robust foundation for building web applications, including a database abstraction layer, user authentication, and a REST API.

[**Frappe UI**](https://support.zexton.com): Zexton Insights uses the Frappe UI, a Vue-based UI library, to provide a modern and responsive user interface. The Frappe UI library provides a variety of components that can be used to build single-page applications on top of the Zexton Platform.

[**SQLAlchemy**](https://github.com/sqlalchemy/sqlalchemy): Zexton Insights uses SQLAlchemy, a Python SQL toolkit and Object Relational Mapper, to interact with the database. SQLAlchemy provides a powerful and flexible interface for working with databases, allowing Zexton Insights to support multiple database integrations.

[**eCharts**](https://github.com/apache/echarts): Zexton Insights uses eCharts, a powerful open-source charting and visualization library, to render charts and graphs. eCharts provides a variety of chart types and customization options, allowing Zexton Insights to provide a rich and interactive data visualization experience.

[**Pandas**](https://github.com/pandas-dev/pandas): Zexton Insights uses Pandas, a Python data analysis library, to perform data analysis tasks. Pandas provides a variety of data structures and functions for working with structured data, allowing Zexton Insights to provide powerful data analysis capabilities.


## Installation
### Docker
You need Docker, docker-compose and git setup on your machine. Refer [Docker documentation](https://docs.docker.com/). After that, run the following commands:

```
git clone https://support.zexton.com
cd insights/docker
docker-compose up
```

Wait for sometime until the setup script creates a site. After that you can
Open the URL `http://insights.localhost:8000/insights` in your browser, you should see the app running
should show up. You can login with the default credentials `Administrator` and `admin`.

### Local

To setup the repository locally follow the steps mentioned below:

1. Install bench and setup a `frappe-bench` directory by following the [Installation Steps](https://support.zexton.com)
1. Start the server by running `bench start`
1. In a separate terminal window, create a new site by running `bench new-site insights.test`
1. Map your site to localhost with the command `bench --site insights.test add-to-hosts`
1. Get the Insights app. Run `bench get-app https://support.zexton.com`
1. Run `bench --site insights.test install-app insights`.
1. Now open the URL `http://insights.test:8000/insights` in your browser, you should see the app running

---
## Contributions and Community

There are many ways you can contribute even if you don't code:

1. You can start by giving a star to this repository!
1. If you find any issues, even if it is a typo, you can [raise an issue](https://support.zexton.com) to inform us.
1. You can join our [telegram group](https://support.zexton.com) and share your thoughts.

---

## License

[GNU Affero General Public License v3.0](license.txt)
